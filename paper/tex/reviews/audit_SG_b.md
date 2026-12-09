# Statement audit SG_b (sample)

Scope: the 45 sampled results listed in the assignment, as they stood in the section files. For each result the printed statement was compared with the first Lean root on its `\Lean` line. Definitions and structures were unfolded with `rhq.py` and `rhx.py`. Where the first root covers only part of a multi-part statement, the other parts were checked against the roots named for them.

Verdicts: 39 EXACT, 3 DEVIATION, 1 WRONG, 2 NOT CHECKED. Statements corrected: 4. Files recompiled: P10_S8_a, P10_S8_c, P12_S6_a. Each has 0 undefined control sequences; P10_S8_c also reports 31 overfull boxes, which come mostly from long `\Lean` lines.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P10.S2.R01 | GlobalTheory.CuspRep.CG.IsRegAlg | EXACT | Junk default `infChar = 0^a` is stated explicitly. Checked IsRegAlg, Good, InScope, PlaceOK, Weak/AttachedSys/FrobEig/algSat, ClauseAt, SphAt, satWD, SphericalLevelCondition, Core/CoreAll. | none |
| P10.S2.R02 | GlobalTheory.UnitaryBC.UA | EXACT | Checked UJ, IsAutFormU/RepU, HasWeightAt, SatU, FieldOK, Row9.FieldOK, InertOK, UsPl, TyEll, SameWtOff, WtLac, GapJ (getD junk unreachable for a multiset of size a), DGen, GenOf (vacuous if the size is not a), Lacunary, GenericMul. | none |
| P10.S2.R03 | UpperTheory.Gal.TP.Sub.charEx | EXACT (classical stronger form) | charEx only asserts that a continuous assignment exists, plus injectivity. The printed "unique" character compatible with Artin reciprocity is classical, by density, and Origin C. (i) to (iii) match CharEx/Cl, CharAbove (hk) and AlgebraicCharacterWD (alg). (b) matches IsoOne; (c) matches DeRhamPotSemistable and isSstAt_of_isCrysAt. | none |
| P10.S4.R13.L2 | UpperTheory.Ru.crystallineComparison.wZero | EXACT | "Any N0 with (M0+1)^M0 ≤ q^N0" is justified because wzLocal takes this bound as its only constraint on N. (b) matches SiteAnn. | none |
| P10.S4.R13.L3 | ...crystallineComparison.finAll | EXACT | Checked FinAll, PB/PBg, IsInv, IsHk, Model.Sm (projective, strictly semistable, smooth). The order "for all B, there exists N" matches. | none |
| P10.S4.R13.L4 | UpperTheory.Gal.Int.Geo.geoSide_of | EXACT | GeoSide/InCrys/AnnD with ψ = φ^f. The ℓ-adic density is part of LocBridge (j_dense). | none |
| P10.S4.R13 | ...crystallineComparison.phiStep | EXACT | PhiStep: IsPiece, CongAt, HasRoots (heckePol, rootPol), PhiK. | none |
| P10.S4.R14 | UpperTheory.Gal.Int.Geo.steps_holds | EXACT (stronger form in (c)(iii)) | Steps fields CutStep, TwES, TwCrys, TwJ, TwPhi, PhiOf, SatCard, JumpsOf and RichOf all checked. In (c)(iii) the print puts the lacunary Hodge–Tate weights at v with τ induced, whereas HTRichEx is existential in w and τ. The proof of richOf builds them at v with an induced τ, so this is a correctly proved stronger form. | none |
| P10.S8.R08.L3 | UpperTheory.TP.RealPair_k | WRONG | RealPair_k assumes `X.J = 1` and `W.J = δ • 1`; the print omitted both hypotheses. The weights `lam w` are DomWeight. | Added "with Gram matrix J_X = I_n" and "J_W = δ I_d for some δ ∈ E^×", plus "dominant weight". The proof already treats exactly this case. |
| P10.S8.R08.L6 | UpperTheory.TP.LiftAut_k | EXACT (minor stronger parenthetical) | Matches LiftAut_k, ProjEx and ReadLift_k. The parenthetical "P_{U'}\|_{U'} = id" is not in ProjEx; it follows from semisimplicity of the space of automorphic forms. | none |
| P10.S8.R16.L1 | UpperTheory.Gal.Int.Core.core_of_limU | EXACT | RoadU.Core = Ex .csd ∧ SphericalLevelCondition .csd. | none |
| P10.S8.R16.L4 | UpperTheory.Gal.Int.Inp.ex_all_of_good | EXACT | ex_all_of_good and holdsS_*: from good scope to all. The Inp hypothesis is discharged by inp_holds. | none |
| P10.S8.R16 | UpperTheory.Gal.Int.coreAll_of | EXACT | CoreAll = Ex .all ∧ SLC .all c. The hypotheses are discharged downstream (galoisLocalGlobal_of_geometry_lift). | none |
| P10.S8.R17.L1 | GalTw...UnlinkedChars.rc_unlinked_chars | EXACT | Unlinked = y ≠ z·\|·\|. The Inq hypothesis is discharged by inq_holds. The "in particular" isomorphism follows from N = 0 and equal characteristic polynomials of Frobenius-semisimple classes. | none |
| P10.S8.R19.L2 | UpperTheory.Gal.NearKilling.allLift_holds | DEVIATION | AllLift allows any set S, while the print had S finite (narrower). Fld/Tower require every layer X_i to be CM and abelian over E, which the print left implicit ("as in L1"). | S is now "a set (not necessarily finite)"; added "with every X_i a CM field abelian over E". |
| P12.S5.R01 | UpperTheory.V.HV.Host | EXACT | Checked Host, N, H, Big, X, th0, kap, th1, chiP, c2, f0/n0 (junk 0 when gcd(ℓ,M) > 1 is stated in the print), Sb, Tb, R1, nII, nIII, the cases, hostIndex, bchiFacts, hostComp, hostTh1, cmDatum bounds and cases. | none |
| P12.S5.R02.L1 | UpperTheory.V.Base.control | EXACT | gamU = cyc ≡ 1 mod ℓ^{qExp}; shaFam; restriction is injective with range equal to the U-invariants. | none |
| P12.S5.R02 | UpperTheory.V.X.zOne | EXACT (stronger form in (d)) | (a) zOne, (b) zQuad, (c) PropZ. (d): CountZ requires Big(t), but the proof of countZ never uses it and gives Vlen = 0, so the printed "V' = 0 without Big" is correctly proved. | none |
| P12.S5.R03 | UpperTheory.V.HV.hostOdd | EXACT (explicit constant) | (a) hostOdd, (b) ivField. In (c) the printed C = ℓ·cond·ℓ^v + 3 is the witness chosen in the proof of countIV (CountIV says only "∃ C"). | none |
| P12.S5.R04 | UpperTheory.V.HV.vsOrd | EXACT | vsOrd, vsField, CountVs (CaseV ∧ 2^{c2} < R1, e = 1). | none |
| P12.S6.R04.L2 | UpperTheory.V.Alg.M.fin_holds | EXACT | IsWRing, M2, M4, Covers. | none |
| P12.S6.R04.L4 | ...Alg.M.admissibility_holds | DEVIATION | Lean needs only SpansCot F, SpansCot G, M2 and M3 (zi_holds needs none of these). The print additionally assumed F_r ∈ I_x^{(2)} and all of (M1), which made it weaker but still true. | Hypotheses replaced by "F and G span Cot_{-1}, Cot_{-2} up to torsion, (M2), (M3)". Ledger remark added: the proof of (b) still cites "(M1)" for this spanning property. |
| P12.S6.R04.L6 | ...Alg.M.up_holds | DEVIATION | Same as L4: up_holds needs SpansCot F, G and M2 to M5, not F_r ∈ I^{(2)} or full M1. | Same replacement. The proof uses only L2, L4, (M2) and (M5), so it stays valid. |
| P12.S6.R04 | ...Alg.M.main_holds | EXACT | LemmaM: M1 (r ≥ 1, SmoothPt mDims, SpansCot −1, −2, 0); IsNVal; cotLen ≠ ⊤ and the toNat bound. | none |
| P12.S6.R05 | ...Alg.M.mprime_holds | EXACT | LemmaM'. | none |
| P12.S6.R06.L1 | UpperTheory.V.Alg.framed_univ | EXACT | Hypotheses and conclusion match; IsUnit 2 ⇔ ℓ ≠ 2. | none |
| P12.S6.R06.L3 | UpperTheory.V.Alg.rel_pres | EXACT | (a) = rel_pres, including minimality modulo n_R. (b) checked against obs_correct and obs_cocycle in outline. (c): the printed equality with dim(ker π_W / n_R)_j follows from (a) and generation. | none |
| P12.S6.R06 | UpperTheory.V.Alg.lemmaP | EXACT | LemmaP: all hypotheses and conclusions (1) to (3). | none |
| P12.S6.R07b | UpperTheory.V.Z.Bc.QuadBC2 | EXACT | QuadBC2 (IsQuadCharOf, IsoTwist, IsBC) and DescS (RegInf, Gap2, SplitBC). | none |
| P12.S6.R11.L3 | ...Win.N.countK_alt | EXACT (note) | The first root is the eigensystem count (CountKAlt). The printed (a) and (b) are the trace-datum consequences (frobenius_trace_count_bound_of_cm/rat…), which match: TrData bounds √q+2 and q^e-integrality, Classifies at σ^{-1}, and Adm2A for (b). The arithmetic of the bound in (c) was checked. | none |
| P12.S8.R02.L1 | UpperTheory.V.Th.Det.polNorm | EXACT (stronger in (a)) | polNorm and regDet/DetQ. The printed z'(c) = 0 holds for the X0 = −z(c)/2 built in the proof. | none |
| P12.S8.R02.L2 | UpperTheory.V.Th.Nm.selfDual | NOT CHECKED | The first root selfDual is only a normalisation step. (a) was checked against the private assembly `nmAbs` (TOrdVan.lean), which is not on the Lean line, and agrees. (b) (EtOf) and (c) (b1O, b1absO, oneLevelO, dualNO, presCnts; the exponent m(n[L+:Q] + nq) + C) were not fully unfolded. | none |
| P12.S8.R02.L3 | UpperTheory.V.Th.core_alt_bis | EXACT | DenseThresholdMainCase / OrdZero / AutomorphicPointLocallyGeneric. | none |
| P12.S8.R02.L4 | ...adjoint_lifting_of_cohomology | EXACT | AdjointLiftingTheorem: Par (weight-parameter condition), AdZero with IsForm over ℤ_ℓ. | none |
| P12.S8.R02 | UpperTheory.V.Th.core_alt_bis | NOT CHECKED | (e) = AdjointLiftingTheorem (EXACT). The first root is the L3 core, not a printed part. Parts (a) to (d) (RigidityFirstCase/rigIUE_alt, rigII_a_alt, hostRigidUE_alt, rigSp4_alt over Dat/U3 data) were not unfolded deeply enough to decide. | none |
| P12.S8.R08a.L4 | UpperTheory.V.U3.model_upper | EXACT | trDiff, TwoPt, CoversPt, vl = −log_ℓ‖·‖ (the junk value at 0 is never used because trDiff ≠ 0). | none |
| A.3.1 | Formalism.FN.minkowskiIIUpper | EXACT (classical additions) | MinkowskiIIUpper, succMin. The explicit bound in (b)(i) follows from (a) (Lean shortVectors only gives ∃ B). (b)(ii) and (c) match their roots, with the classical sharper Minkowski constant in (c). | none |
| A.3.2 | Formalism.HN.degSupermod | EXACT | DegSupermod, MuChar, hnStep/slopeList/hnPoly definitions. | none |
| A.3.3 | Formalism.F.SlopeInequality | EXACT | (a) = SlopeInequality together with HN.SlopeIneq. (b) and (c) are proved in the paper from (a) (Origin R). | none |
| A.3.5 | Formalism.MainNotions.MinkMult | EXACT | minkowskiM/minkowskiExp (range N+2, range N+1), MinkDiv, DvdFactorial, log bounds, card_finite_subgroup_GL_int_dvd. | none |
| A.3.7 | GlobalTheory.T.genLin_tamagawa_volume | EXACT | GenLinVolume, glVol, covol, haarGL, detNorm, vInv = rd_E/2, fDeg = D. (a) is not formalized; it is classical and its normalisation is consistent. | none |
| A.5.1 | GlobalTheory.Published.StoneVonNeumann | EXACT | Heisenberg law and IsIrrSmoothOf; KudlaSplittingSplitUnitary Levi formula. (c) and (d) checked in outline only. | none |
| A.5.5 | ...Published.SiegelWeilUnitarySchrodinger | EXACT | n < m ≤ 2n, n + r_V < m, fockA, sect with s0 = (m−n)/2; thetaInt is an average (⨍ = vol^{-1}∫). | none |
| A.5.6 | ...Published.SiegelWeilAnisotropicUnitary | EXACT | κ = 1 if rk A < rk B, else 2. | none |
| A.5.7 | ...Published.RegularisedSiegelWeilFirstTerm | EXACT | (a)(i) and (a)(ii) match; (b) = Rsw.ResCore. | none |

## Details for DEVIATION and WRONG

### P10.S8.R08.L3 (WRONG; corrected)
Lean (`UpperTheory.TP.RealPair_k`, GalTPDefs.lean:97-105):
```
... IsPair_k B M χX χW om n 0 d 0 → 1 ≤ n → ∀ e e', IsBr X e → IsBr W e' → n ≤ d →
∀ (δ : E) (mX mW ...), X.J = 1 → W.J = δ • (1 : Matrix (Fin d) (Fin d) E) → HasExp B.emb χX mX → HasExp B.emb χW mW →
∀ U (lam : InfinitePlace F → DomWeight n), IsAutRepU U → (∀ w, HasWeightAt U (B.emb w).1 (lam w)) →
(∀ w k, d + mW w ≤ 2 * (lam w).w k) → ∃ f₀ ∈ M.Pol .., f₀ ≠ 0 ∧ ∃ φ ∈ U, φ ≠ 0 ∧ SameType .. ∧ ∀ w, ∃ lam', IsLiftWt .. ∧ HasType ..
```
The printed hypotheses had "X hermitian of signature (n,0), W skew-hermitian of signature (d,0), with bridges (L2)". The Gram conditions `X.J = 1` and `W.J = δ·1` were missing, and L2's bridges exist for any scalar form δ·I, so the print claimed more than Lean proves. The weights are `DomWeight`, so "dominant" was added as well. The printed parity statement in (a) is stronger than `IsLiftWt`, but it is proved inside realPair_k (parity_of_pk), so it was left as is. The proof (Step 1) already writes "for J_X = I_n and J_W = δ I_d", and its use in R08 has exactly these forms, so no ledger is needed.

### P10.S8.R19.L2 (DEVIATION; corrected)
Lean (`UpperTheory.Gal.NearKilling.AllLift`):
```
∀ E Ω l a, 1 ≤ a → ∀ π χ, InScope .all l π χ → ∀ S : Set (HeightOneSpectrum (𝓞 E)), (∀ u ∉ S, ∃ B, HasSat u B) →
∀ X : UnramifiedFromSplittingCriterion.Fld E Ω, Tower S X → ∃ P χ', Lifts (base π) ⟨X.K, P⟩ ∧ InScope .all l P χ' ∧ ∀ ι r, Weak π ι r → Weak P ι (r ∘ res)
```
`Fld` carries `[IsCMField K] [IsAbelianGalois E K]`, and `Tower S X = ReflTransGen (Layer S) base X`, so every layer is a CM field abelian over E. S is an arbitrary set. The print took S finite, which is narrower and therefore harmless, and left abelian-ness to "as in L1". Both are now explicit. The proof uses neither finiteness of S nor abelian-ness.

### P12.S6.R04.L4 (DEVIATION; corrected; ledger)
Lean (`UpperTheory.V.Alg.M.admissibility_holds`, and `zii_holds` for (b)):
```
IsWRing 𝒜 x → ∀ r s r' s' m (Q : Eqns ..), SpansCot x 𝒜 (-1) Q.F → SpansCot x 𝒜 (-2) Q.G → M2 𝒜 Q.ideal → M3 𝒜 K x Q.ideal → ...
```
`zi_holds` (the first claim of (b)) needs none of M1 to M3, and `Eqns` carries no condition F_r ∈ I^{(2)}. The print assumed "F_r ∈ I_x^{(2)} satisfying (M1), (M2), (M3)", which is weaker but true. The statement now assumes exactly the Lean hypotheses. The proof of (b) cites "(M1)" only for the spanning of F and G, so a Ledger remark asks for that citation to be read as the spanning hypothesis.

### P12.S6.R04.L6 (DEVIATION; corrected)
Lean (`UpperTheory.V.Alg.M.up_holds`): hypotheses `IsNVal`, `IsWRing`, `SpansCot (-1) Q.F`, `SpansCot (-2) Q.G`, `M2`, `M3`, `M4`, `M5 a`, `Covers T`, J homogeneous ⊇ secs(ts Q) and Z; the conclusion is `∀ᶠ d in atTop, χ ≤ 2^(r+1+r') Σ v(ξ a)`. The print additionally assumed F_r ∈ I^{(2)} and full (M1). The hypotheses have been replaced. The proof invokes only L2 (M2, M4), L4 (SpansCot, M2, M3, M5) and (M2), (M5), so it stays valid.

## NOT CHECKED
- P12.S8.R02.L2: (a) agrees with the private Lean assembly `nmAbs` (TOrdVan.lean:113-158). (b) (EtOf, Et/CtrlH/TWBase) and (c) (dual Selmer cardinality bound) were not unfolded far enough to compare the printed hypotheses and exponent.
- P12.S8.R02: (e) agrees with AdjointLiftingTheorem. Parts (a) to (d) depend on U3.Dat, host frames and symplectic data that were not unfolded.
