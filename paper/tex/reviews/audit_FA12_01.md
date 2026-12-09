# Statement audit FA12_01 (Part XII, Sections 1 and 2, files P12_S1, P12_S2_a to P12_S2_e)

Scope: the 53 results listed in the batch. Each printed statement was compared with the first Lean root on its `\Lean` line, and with the other roots on that line where the statement has several parts. The definitions and structures they use were unfolded as far as needed (rhq `sig`/`src`).

Policy used for verdicts. **EXACT** means the printed statement says the same as Lean. It also covers two other cases:
- the paper proves a stronger form, which is named in the table;
- the paper states the Lean statement for the paper's own objects only. Examples are a parameter range the paper actually defines (N ≥ 1, n ≥ 1, a Borel fundamental domain) or a general function instantiated at the one used, such as `Ht = ht^a`. No later result needs the general form, and the table records each such case.

**DEVIATION** means the statement is true but differs from Lean in a way worth correcting.

Totals: 50 EXACT, 3 DEVIATION, 0 WRONG, 0 NOT CHECKED. Three statements were corrected, and none needs proof repair.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P12.S1.R01 | `UpperTheory.V.LDataCardLeFinrank.shaInv` | EXACT | Matches `LData`, `Sha`/`Sha1`/`locFam`, `ShaAbs`, `qzTw`/`zlTw`, `VLen` and `NS`/`Ine`/`Dec`/`IsPlaceOver`. The paper's H^1 also asks for a continuous action, which holds in every use. | none |
| P12.S1.R01.L1 | `…LDataCardLeFinrank.shaLen_eq_shaInv` | EXACT (stronger in (a)) | (a) gives an isomorphism where Lean gives equal lengths; the image equality is `shaInfl`, injectivity is `infUnram`. (b) is `shaLen_congr`/`shaInv_congr`; (c) is `vLenIndep`. | none |
| P12.S1.R03 | `UpperTheory.V.length_eq_add_eigen` | EXACT | (a) matches, including 2 a unit and s·s = 1. (b) is `shaLen_eq_add` (ℓ ≠ 2, E CM) plus `partLenCongr`. (c) is `vvle_of_parts`, with `BoundedHeightTwoPlaceCondition = VVat 2`, `VVminusLe`, `VVplusLe` and `VVle`. | none |
| P12.S1.R04 | `UpperTheory.V.PropA.shaLeV` | EXACT | `PTCase` is "ℓ ≠ 2 or no real places". The equality is `PTShaAt` and the inequality is `shaLeV`. Lean's literature hypotheses (`PoitouTateDuality`, `LocalFinitenessK`, `LocalTateDualityK`) are the cited A.11 results, as is the paper's convention for origin-R results. | none |
| P12.S1.R05 | `UpperTheory.V.Chr.V'_le_V` | EXACT (specialised) | `VS n = ShaU (rho) n ⊤` (classes vanishing on every inertia group, and on D(A) wherever n ∈ m_A) and `eigV` (open normal U ≤ ker θ, ℓ ∤ index) match. `shaLenEq`+`qoBase` give (c), with the isomorphism as a stronger form. `nrm` uses toNat, and the paper states the "0 when infinite" convention. The paper restricts to N ≥ 1 and to locally constant θ, where Lean allows any n : ℕ and any ψ. | none |
| P12.S1.R06 | `UpperTheory.V.HV.redPrime` | DEVIATION | (1) The letter φ is both the Dirichlet character and Euler's totient in "a primitive φ(N)-th root of unity". (2) Part (b) (`Chr.sumBack`) holds for every prime ℓ and every DVR O, but the statement put it under "Assume moreover" (E CM, ℓ odd, ℓ ∤ [E:Q]). The rest matches: `HasLevel`, `levGal`, `evenSet`, and `Vlen = V' N (dirG χ)`. The exponent-roots hypothesis is weaker than Lean's totient one and is correctly proved, because Lean's proof converts to it at once. Abstract O instead of `Coef` is transport by isomorphism. | Totient written as ∣(ℤ/Nℤ)^×∣; (b) now says it needs only O, for any prime ℓ. |
| P12.S1.R08 | `UpperTheory.V.Base.kerResAb` | EXACT | (a) matches `kerResAb`, (b) `Chr.upV`, (c) `Two.shaTwo`, (d) `H0_local_card_bounded_of_cls_ker_le_ker` with `nuBound` and (e) `Chr.nuSum` with `SumLe`. No truncation applies, since ℓ − 1 ≥ 1. | none |
| P12.S1.R07 | `UpperTheory.V.Chr.reduction_to_dirichletChar_any_level_of_le` | DEVIATION | φ is used for both the totient and the characters, as in R06. `loss`, `lossAll`, the N′ ≠ 0 version and `HV.lossLe` (b) all match. | Totient written as ∣(ℤ/Nℤ)^×∣. |
| P12.S2.R00a | `UpperTheory.V.Kum.XDual` | EXACT | Matches `XDual`/`Dinf`/`Xinf` with cycU = U ∩ ker cyc, `XP`/`XX`, `cZero`, `GenLE` and `IsTower` (complex, HasMuQ, 1 ≤ R, GenLE). | none |
| P12.S2.R00a.L1 | `UpperTheory.V.Tower.muQ` | EXACT | (a) gives clauses 1–4 of `muQ`. The `Procyc` clauses are left out, but they follow at once from the stated ones. (b) is `layerUniq`, where Lean's truncated n − c0 is written out as max(n − c0, 0). (c) is `isTower_iff`/`rankN`. | none |
| P12.S2.R00b | `UpperTheory.V.Tower.step0` | EXACT | `xTw e γ = cyc(γ)^e·xRep γ`, with `funRep` (g·φ)(w) = φ(g⁻¹wg), `IsGen` and `cokerLen`. (a) is `layerGen`/`exists_descends`. | none |
| P12.S2.R02 | `UpperTheory.V.ZK.SLayer` | EXACT (stronger) | Lean only asserts that a number field L′ exists, with no algebra map; the paper's L′ is an extension of L, which the proof constructs. Every listed bound matches. | none |
| P12.S2.R03.D1 | `UpperTheory.V.ZK.TopRoot` | EXACT | Matches `TopRoot`, `Lay`, `EqHom` (finsum), `DivDel`, `nrm`, `Res` and `ordP`/`actP`. | none |
| P12.S2.R03 | `UpperTheory.V.ZK.SSha` | EXACT | All hypotheses and the conclusion ∃ s, shaInv = s ∧ ℓ^s ≤ B match. | none |
| P12.S2.R04.D1 | `UpperTheory.V.ZK.Ch` | EXACT | Matches `bd` (contractNth; the last face drops g_m), `prism`, `Cyc`/`Bd`, `Cq`, `zc` and `dt`. | none |
| P12.S2.R04 | `UpperTheory.V.ZK.SChain` | EXACT | Matches `SChain`, `SPrism`, `SPrismMul`, `SZc` and `SRel`. | none |
| P12.S2.R05.D1 | `UpperTheory.V.ZK.Fam` | EXACT | Matches `Fam`/`IsAdd`/`HasVal`/`chi`/`cj`/`sumRep`, and `IsPrimFam` with stab = padMat (diag(M, I)) and psi (lexicographic). | none |
| P12.S2.R05 | `UpperTheory.V.ZK.STrans` | EXACT | Matches `STrans`, `SCoc`, `STheta` and `SPhi`. | none |
| P12.S2.R07.L1 | `UpperTheory.V.ZK.SEta` | EXACT | — | none |
| P12.S2.R07.L2 | `UpperTheory.V.ZK.SStein` | EXACT | v_P(x) ≤ exp(−a) is ord_P(x) ≥ a, with ord_P(0) = ∞. | none |
| P12.S2.R07.L3 | `UpperTheory.V.ZK.Cl.CChain` | EXACT | (b) is `CFree`; (c) is `CFree`+`CTriv`. | none |
| P12.S2.R07.L4 | `UpperTheory.V.ZK.Cl.CSplit` | EXACT (stronger in (c)(ii)) | (a) is `CSplit`/`Split`. (b) is `CRes`+`CMat` (`IsBU`, `InLoc`). (c)(i) is `CMu`/`IsMu`/`RedV`. In (c)(ii) the paper gives an explicit π whose kernel is exactly (ker ϱ0)O_F^I; Lean's `CInt` only asserts some π with kernel contained in it. | none |
| P12.S2.R07.L5 | `UpperTheory.V.ZK.Cl.CBlockVal` | DEVIATION | In (b), ϑ was required to satisfy ϑ(y) = v(w) whenever Res_ϱ(y, w). Under this section's conventions w ranges over the field, so v(0) would be needed and is undefined. Lean's `CVal` asks for this only when u ∈ kˣ. (a) matches `CBlockVal`; `Carries` and `repC` match. | Added "w ∈ F^×". |
| P12.S2.R07.L6 | `UpperTheory.V.ZK.Cl.CBetaDiv` | EXACT | Matches `polAct`/`polE`/`pol`. (a)(ii) is `CBetaVal` with p = P_{e′}; (b) is `CGtNe`; (c) is `CGtEq`. | none |
| P12.S2.R07 | `UpperTheory.V.ZK.SClass` | EXACT | `pe` and `red` match. | none |
| P12.S2.R08 | `UpperTheory.V.ZK.SDetect` | EXACT | — | none |
| P12.S2.R14.L1 | `PositivityTheory.KB.sChain` | EXACT (specialised in (d)) | (a) is `SChain`+`SEv`, (b) `SSep`, (c) `SBridge`, (d) `SStab`+`SFin`. Lean's `SStab` covers any Dedekind domain; the paper states it for O_L. | none |
| P12.S2.R14.L2 | `PositivityTheory.KB.sAff` | EXACT | — | none |
| P12.S2.R14.L3 | `PositivityTheory.KB.sHecke` | EXACT | `hecke` is the average over right cosets of Γ ∩ q⁻¹Γq of F(qγ·), with `qel` = diag(π, 1, …). Lean's N0 is in ℕ; the paper asks N0 ≥ 1, which is trivial. | none |
| P12.S2.R14.L4 | `PositivityTheory.KB.sHt_of` | EXACT | Matches `ht`, `lam`, `dualH` (H^{−T}), `actM`, `KT.q` and the `PU` fields (smooth, locFin, sum_one, overlap, homog, bdd, deriv). | none |
| P12.S2.R14.L5 | `PositivityTheory.KB.TwSMInt2.sMom_of` | EXACT (stronger) | Lean says ∃ N0 for an a.e. fundamental domain (`Dom`). The proof (`sMom_of_parts`) uses N0 = A + 2 and the Borel set `RightCosetSpace.fundamentalDomain` (a MeasurableSet with exactly one representative), as the paper states. | none |
| P12.S2.R14.L6 | `PositivityTheory.KB.sStokes_of` | EXACT (specialised in (b)) | (a) is `SStokes`, (c) is `SCen`. For (b), `SWhit` takes any Γ-invariant Ht ≥ 0 with a `PU` bound; the paper takes Ht = ht^a, the only case used. | none |
| P12.S2.R14.L7 | `PositivityTheory.KB.TwAG.aGood` | EXACT (stronger in (a)) | (a) gives C^∞ and d_ext ω = 0 where `AGood` gives goodness. (b) is `FFT`; `tmR` uses Im where the paper writes Re(i·), which has the same span. (c) is `SWtOdd`/`WSys`. The odd-k primitive-cycle clause of the secondary root `sInv` is not stated. Its only user (`sSurj_of`, R14.L10) cites only L7(a). | none |
| P12.S2.R14.L8 | `PositivityTheory.KB.sMean_of` | EXACT (specialised) | Matches `SMean`/`SLoc`. Lean covers any `Dom`; the paper states Borel fundamental domains. Integrability is equivalent because fr(ω) is continuous. | none |
| P12.S2.R14.L9 | `PositivityTheory.KB.sPrime_of` | EXACT | (a) is `SPrime`: L is totally complex, so the norm is the absolute norm. (b) is the case K_ij = W_i ∩ W_j of `SpectralGap.Hilb`, in operator-norm form. (c) is `SGap`/`Lz`. Lean's Bochner integral being 0 does not arise, since f² is integrable on a set of finite measure, so f is integrable. | none |
| P12.S2.R14.L10 | `PositivityTheory.KB.sSurj_of` | EXACT | `SSurj` (n0 ∈ ℕ; the paper takes n0 ≥ 1). | none |
| P12.S2.R14 | `UpperTheory.V.ZK.bOdd` | EXACT | `BOdd`/`zSeq` match. | none |
| P12.S2.R17.L1 | `GlobalTheory.T.seqChain_boundary_comp_boundary_apply` | EXACT | Cone formula, cone bounding, `exists_homologous_cycle…`, `seqComplex_exactAt_of_all_links_exactAt`, `exactAt_of_links_cone`, `zigzag_double_complex`+`exists_bd_of_vbd_eq_of_oneTerm_cycle`. | none |
| P12.S2.R17.L2 | `GlobalTheory.SeqCx.linkExact_of_stableRangeLe` | EXACT | Matches `StableRangeLe`, `LinkExactLow`/`LinkExactAff` and `uniM`. | none |
| P12.S2.R17.L3 | `GlobalTheory.T.exists_GL_splitSeq_standard_of_stableRangeLe` | EXACT | — | none |
| P12.S2.R17.L4 | `GlobalTheory.T.splitSeq_exactAt_of_two_mul_add_stableRange_le` | EXACT | — | none |
| P12.S2.R17.L5 | `GlobalTheory.T.shapiro_lemma_transitive_groupHomology` | EXACT | `ptMap` is a ↦ single ξ0 a. (b)(i) is `splitSequence_rep_complex_exact`+L4 at p = 0; (b)(ii)–(iii) is `splitSeq_firstPage_iso_and_differential`. | none |
| P12.S2.R17.L6 | `GlobalTheory.T.homology_row_exact_of_stabilisation_pattern` | EXACT | (b) is `quillen_stabilisation_surjective_bottom`, (c) is `…_injective_bottom`. | none |
| P12.S2.R17 | `PositivityTheory.v8.KStability.kStability` | EXACT | `Published.KStability`. | none |
| P12.S2.R17.rem | (remark, no root) | EXACT | The van der Kallen citation and the cross-reference to A.11.5(b) check out. | none |
| P12.S2.R19.L1 | `UpperTheory.V.KH.shift` | EXACT | `bound`, `TorsLe`, `OrbLe`/`StabLe`, `l1`; "in particular" is `mainFace`/`FaceExactTo`. | none |
| P12.S2.R19.L2 | `UpperTheory.V.ConeExtensionAcyclic.acyc_simp` | EXACT | Matches `Good`, `Vert`/`IsVert`, `normalCone`, `posDual`, `nerve`, `Acyc`, `FaceClosed` and `simp_span`. | none |
| P12.S2.R19.L3 | `UpperTheory.V.KT.sx_exact` | EXACT | `orb`/`orbBound`/`I0`/`RR`, `orbnum` (N ≥ 1), `stab` and `qR`. | none |
| P12.S2.R19 | `UpperTheory.V.ZK.torsAll` | EXACT | Lean asserts ∃ C; its proof takes C = 24, as stated. `kBound`; (a) is `tors_le` with s = 3^{nN²}. | none |
| P12.S2.R21.L1 | `UpperTheory.V.ZK.Up.descend` | EXACT (stronger) | (a): `Descend` gives only ∃ x, φ x = Φ(z mod q); the paper's φ([z]) = Φ(z mod ℓ^ν) is the construction in the proof. (b): `ZVal` has ∀ n t ∃ u; the paper's u does not depend on n or x, which its proof shows (u depends only on ℓ, k, ν). (c) is `Bock`. (d): `TorsStab` gives equal cardinalities, the paper an isomorphism through R17. | none |
| P12.S2.R21.L2 | `UpperTheory.V.ZK.Ct.cardEQ` | EXACT | `Dat` contains `two_le : 2 ≤ a`, so the truncated a − 1 and a^{d0} − 1 never truncate. `EQ` = ker d/(del(ker d) + torsion). | none |
| P12.S2.R21.L3 | `UpperTheory.V.ZK.Ct.cardW` | EXACT (stronger variant in (c)) | (a) is `cardW`+`eqHomLe`; (b) is `selLCard`+`selInvLe`+`selInj`. In (c), Lean's `kerF` maps W to F^×/(F^×)^{ℓ^ν}, while the paper maps to the coarser F^×/((F^×)^{ℓ^ν}·μ(F)). Its image is a quotient of Lean's, so the printed inequality is stronger, and the paper's proof covers the larger kernel (the torsion argument after applying δ). | none |
| P12.S2.R21 | `UpperTheory.V.ZK.sUpperOf` | EXACT | (a) is `SUpper` (`tc` is finite by R19(a)), (b) `SFew`/`Few` (DivDel matches the divisor convention), (c) `SCount` (`gens` = g(L)). | none |

## Details for the DEVIATION results

### P12.S1.R06 (Reduction to characters, ℓ ∤ [E:Q])

Lean evidence.
- `UpperTheory.V.HV.redPrime`. Hypotheses: `[HasEnoughRootsOfUnity c.O (Nat.totient N)]`, `T = Chr.evenSet c.O H e`, `e ≠ 0`. Conclusion: `plusLen D e * eO l c.O ≤ ∑ ψ ∈ T, Vlen Ω c e ψ`.
- In the paper, φ denotes the characters. The printed statement also wrote φ(N) for the totient, in the same statement, which is fault (d).
- `UpperTheory.V.Chr.sumBack` is stated for any `(l) [Fact l.Prime]` and any DVR `O` finite over ℤ_l. It needs no field E and no condition on l.
- The printed (b) sat under "Assume moreover that E is a CM field, ℓ is an odd prime with ℓ ∤ [E:Q], …", so it was asserted only for those ℓ. That is weaker than Lean, and Lean uses `sumBack` in `HV.sumOut` as well.

Changes:
1. "a primitive φ(N)-th root of unity" now reads "a primitive ∣(ℤ/Nℤ)^×∣-th root of unity".
2. (b) now opens with "this part uses only O: it holds for every prime ℓ and every O as in R05, without the other assumptions above".

The printed proof of (b) uses only e_O ≥ 1, so it still covers the statement. The proof of (a) still writes "exp(Q) ∣ φ(N)" with φ meaning the totient. That is proof wording only and was not edited, since this audit covers statements; an editor may want to change it to ∣(ℤ/Nℤ)^×∣.

### P12.S1.R07 (Reduction to characters with loss, any odd ℓ)

Lean evidence. `UpperTheory.V.Chr.reduction_to_dirichletChar_any_level_of_le` has hypothesis `[HasEnoughRootsOfUnity O (Monoid.exponent ((ZMod N)ˣ ⧸ H))]`; its sums run over `χ ∈ T` with T = `evenSet O H e` or `evenSet O H (e+1)`. The printed statement sums over φ ∈ E^±(H,i) and also wrote "primitive φ(N)-th roots of unity". The mathematics is the same as Lean; only the letter clash was a fault.

Change: "primitive φ(N)-th roots of unity" now reads "primitive ∣(ℤ/Nℤ)^×∣-th roots of unity". The proof does not change.

### P12.S2.R07.L5 (Block-diagonal evaluation of additive families), part (b)

Lean evidence. `UpperTheory.V.ZK.Cl.CVal` has the hypothesis `∀ f : Fˣ → ZMod q, (∀ x u, Res r x u → f x = Multiplicative.toAdd (v u))`, where `Res r α (u : kˣ)` requires a unit u. Here v : kˣ →* C_q is defined only on units.

The section's conventions define Res_ϱ(y, w) for any w in the field. The printed hypothesis "ϑ(y) = v(w) whenever Res_ϱ(y, w)" therefore covers w = 0, which happens whenever y ∈ F^× has positive valuation at the prime of ϱ, and there v(0) is undefined.

Change: the hypothesis now reads "whenever w ∈ F^× and Res_ϱ(y, w)". The proof uses ϑ only at Res_ϱ(σ(δ(z))), which lies in F^× by R07.L4(b). The ϑ built in the proof of R07 is defined exactly for w′ ∈ F^×, so neither proof needs repair.

## Compilation

- `build_section.py P12_S1.tex --name P12_S1_audit`: OK, 0 undefined control sequences (9 undefined references to other files).
- `build_section.py P12_S2_b.tex --name P12_S2_b_audit`: OK, 0 undefined control sequences (23 undefined references to other files).
- P12_S2_a, P12_S2_c, P12_S2_d and P12_S2_e were not changed.
