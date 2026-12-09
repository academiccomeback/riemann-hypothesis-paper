# Statement audit W2D7_a

Scope: 29 results in P7_S7_e, P7_S7_f, P7_S7_j, P8_S5_c, P8_S5_e, P8_S5_f, P8_S6_b.
Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read with `analysis/rhq.py` and direct reads).

Totals: 20 EXACT, 5 DEVIATION, 4 WRONG, 0 NOT CHECKED. 9 statements corrected. One Ledger remark added (after L25 in P7_S7_f).

All six changed files recompiled with `build_section.py` (`<key>_audit`): 0 undefined control sequences in each; the remaining undefined references point to other files.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P7.S7.R40.L38 | `ColumnSystems.Pf.restFacSys_of` | DEVIATION | (a) was stated "for every such X,O,w,mu,n,beta" with no reference to the constants. Lean proves the implication at each fixed choice of constants (`facSysAt_of`) and then moves it through `TransportedAlt`. Several terms were undefined: "full factorisation system", "piece_{j,a}", "pre-system degree/order bounds". "total w-weight" reused w, the uniformiser | Defined a factorisation system (the fields of `FacSys`). Defined piece_{j,a} = X^{P_{j,a}} times the lift of K_{j,a}, homogeneous of normal degree o_{j,a}. Pointed the unlisted bounds to `ColSys` and `PreSys`. "total w-weight <= o+e" became "all monomials of normal degree <= o+e". (a) now holds at fixed constants where (i)-(iii) hold. (b) now says the conclusion of (a) holds under T and RestAsmRT holds |
| res:P7.S7.R33.L25 | `Pf14.spdeg` | WRONG | (ii) defined the monoid Sy by a realisation property: every generator H, multiplied by any H_0 of normal degree 0, is realisable. Lean's `SyS` is the additive closure of `Sy o P`: P is homogeneous of normal degree o, and w^o P lies in the additive closure of (key product of order o) times (O-integral polynomial in non-normal top variables). Lean proves (a) and (b) only for this structural monoid (`RestMon`, `GeneratorImageIsSymbol`). Under the printed definition, (ii)(a) would make X^l D^sharp realisable by itself, before the localiser factor D^flat is applied; Lean does not prove this | Replaced the definition in (ii) with the key-product definition (keys as in `IsKey`, factors h as in `bc_IT`). Added (ii)(c): Sy is closed under multiplication (`SyS_mul`). Added a Ledger |
| res:P7.S7.R33.L30 | `PairMembershipBlocks.restMEM_of_last` | DEVIATION | (ii): in Lean (`Proposition5At`), D_X is chosen before the universal quantifier over F^op (`∃ DX, ... ∧ ∀ G, ...`). The paper chose D_X after F^op, a weaker statement. The operator closure in Lean is applied to the K-span of the B_l D, not the O-span | D_X moved before "for every F^op"; "O-span" changed to "K-span" |
| rem:P7.S7.R33.formal | `L2.G.loc_proved` (theorem's roots) | EXACT | -- | -- |
| res:P7.S7.R41a.D3 | `FormalGroupSystem.admitted` | DEVIATION | The preamble says "In (A2) to (A9), j < m", but (A6) is `adm6`: `∀ j ≤ X.mm`. The printed (A6) also says "For j <= m", so the definition contradicted itself. All 13 clauses were checked against `adm1`...`adm11` and matched | Preamble now reads "j < m (in (A6), j <= m, as stated there)" |
| res:P8.S5.R06.L15 | (see P8_S5_c) | EXACT | -- | -- |
| res:P8.S5.R06.L16 | `VolPinAsm.dictC_holds` | DEVIATION | (i) put x_n in N(u)_∞. `DictC` gives only `∃ (c : X.B.I.Ginf)`, an element of G(F_∞) | x_n ∈ G(F_∞) |
| res:P8.S5.R06.L17 | (see P8_S5_c) | EXACT | -- | -- |
| res:P8.S5.R11.L15 | (see P8_S5_e) | EXACT | -- | -- |
| res:P8.S5.R11.L4 | | EXACT | -- | -- |
| res:P8.S5.R11.L11 | | EXACT | -- | -- |
| res:P8.S5.R11.L6 | | EXACT | -- | -- |
| res:P8.S5.R11.L14 | `L2.SG.Pf.residue_le_height_nonprime` | DEVIATION | (i) is exact. (ii) and (iii) use "tied local family" and the statements (M), (H), (E), (O), (W), (P), which are defined only in the proof of the later L7. As printed, the statement was not determinate | Added a first sentence: these notions are the ones spelled out in the proof of res:P8.S5.R11.L7 |
| res:P8.S5.R11.L7 | | EXACT | -- | -- |
| res:P8.S5.R11.L12 | `NGPin.stepPinExists` | WRONG | (ii) claimed the factorisation for every representative of pt(t) at infinity. Lean's `FormNGC` concludes only for `gamW X u u' w`, the chosen representative (`if h : ∃ γ, IsPtRep … then h.choose else 1`) | (ii) restricted to the representative chosen in res:P8.S5.R11.L5 (iii) |
| res:P8.S5.R11.L13 | | EXACT | -- | -- |
| res:P8.S5.R11.L8 | (see P8_S5_e) | WRONG | (ii) had the same fault as L12 ("for every such representative") | Same restriction to the chosen representative |
| res:P8.S5.R11.L10 | | EXACT | -- | -- |
| res:P8.S5.R11.L9 | | EXACT | -- | -- |
| res:P8.S5.R14.L9 | (see P8_S5_f) | EXACT | -- | -- |
| res:P8.S5.R14.L4 | | EXACT | -- | -- |
| res:P8.S5.R14.L8 | | EXACT | -- | -- |
| res:P8.S5.R14.L5 | | EXACT | -- | -- |
| res:P8.S5.R14.L10 | | EXACT | -- | -- |
| res:P8.S5.R14.L6 | | EXACT | -- | -- |
| res:P8.S6.R06.L4 | (see P8_S6_b) | EXACT | -- | -- |
| res:P8.S6.R06.L5 | `CompanionTheory.Lime.BM.ampUnif_holds` | WRONG | (ii): the right side in Lean is `orbSqO`. Its admissible g satisfy `IsPtRepO`, which is `ZhatO k r z z' g = ptMat γ` with `ZhatO a b = (-1)^(r-b) * Zhat a b`. The paper used the orbital norm O_L(F;p) of R14.D1, whose condition is `Zhat_L(g) = M_p` (`IsPtRep`, `orbSq`) | Right side changed to O^O_{L(W,A)}(F;p). Z_O and O^O are defined inside the lemma |
| res:P8.S6.R06.L6 | | EXACT | -- | -- |
| res:P8.S6.R06 | | EXACT | -- | -- |

## Details for DEVIATION and WRONG

### res:P7.S7.R40.L38 (DEVIATION)
- Lean: `restFacSys_of (hA : admitted D) (hC : RestCols) (hP : RestPre) (hT : RestTCore) : FacSysCondition` is proved as `TransportedAlt.mono (fun … h => facSysAt_of hA.(HyperplaneRank) hA.(DefiniteRankOne) h.1.1 h.1.2 h.2) ((hC.and hP).and hT)`. The core lemma `facSysAt_of` is pointwise: `ColsAt C… → PreAt C… → TCoreAt C… → FacSysAt C…` at the same constants. `FacSysCondition := TransportedAlt (FacSysAt …)`; `restAsmRT_of_facSys : admitted D → FacSysCondition → RestAsmRT`.
- `FacSysAt` concludes `Nonempty (FacSys C0 Cde CE1 CE2 X O S.w mm n (ordFam β) (symFam … β s))`. The fields of `FacSys` are: `fac` (IsFac for each factor), `sgHom` (normal-degree homogeneity), `liftPol`/`sgPol` (common multidegree d_a), `rigA`/`rigLift`/`rigInt` (rigid factor with lift = w^{oR} sgR), `clean` (InWjRg at every g' off the rational plane of I with order o + c), `total` (in Pol(hhDegs)), `ordEq` (oR + Σ mult·od = o), `symEq` (product of the sg equals σ), and `core` (membership in `SSe` for partial removals). These are now written out in the statement.
- `ColSys.facC : IsFac w (fC a) (oC a) (monomial (pl a) 1 * ioD … (Kc a))` and `homC : HomW (ndHom X) (oC a) (…)`. So the "piece" is a monomial times the lift of K_{j,a}, and the homogeneity condition applies to the piece.
- `TCoreAt`: `∀ m ∈ (…).support, ndM X m ≤ ordFam … β + e`. This is a bound on the normal degree, so "w-weight" was the wrong name.
- The paper's transport operator T (res:P7.S7.R40.L34: one factor H >= 1 with thresholds 1000(CE1+CE2+1)(Cc+1)H) is not Lean's `TransportedAlt` (nested ∀∃ thresholds). L34 is outside this batch. With L34's T, (b) still follows from the pointwise (a), because T is monotone in H and therefore closed under conjunction. L34 itself should be re-audited.
- The printed proof establishes the pointwise form, so no Ledger was needed.

### res:P7.S7.R33.L25 (WRONG)
- Lean (`GeneratorImageIsSymbol.lean`): `Sy o P := (∀ m ∈ P.support, normDeg r m = o) ∧ C(w^o) * P ∈ AddSubmonoid.closure (bc_agen w Fr Q g o 0)` and `SyS := AddSubmonoid.closure {P | ∃ o, Sy … o P}`.
- `bc_agen J _ = {A1 * H | bc_KP … A1 J ∧ bc_IT Fr H}`. `bc_KP` is a product of `ka0` over a list of `IsKey` triples on tops, with orders summing to J. `IsKey … ka o ka0 := InA ka ∧ o ≤ 2Q ∧ (ka0 homogeneous of normal degree o) ∧ InWj w ka0 o ∧ InWj w (subst g ka − ka0) (o+1) ∧ ∀ g', IsGLW g' → ordGe g' ka o`. `bc_IT H`: H is the image of an O-polynomial in non-normal variables on tops.
- (ii)(a) is `RestMon`: `∃ o, Sy … o (monomial l 1 * DkQ)`. (ii)(b) is `GeneratorImageIsSymbol` with `GeneratorSpanInclusion` (`seg_SyS`). (iii) is `SyS_compZ` plus `core` in `exists_pol_family_of_mem_gen_of_vsDeg_le`. Closure under multiplication is `symbolGeneratorData.SyS_mul`.
- The printed monoid was the semantic one. Lean does not show that its generators X^l D^sharp are realisable before D^flat is applied, so (ii)(a) was not what Lean proves.
- Ledger added after the "not reconstructed" line of L25. It records two gaps. First, (ii)(c) still needs a proof. Second, the proof of res:P7.S7.R33.L15 (outside this batch) argues closure under multiplication through realisation witnesses F_1, F_2. That argument no longer applies; it must use (ii)(c) instead.

### res:P7.S7.R33.L30 (DEVIATION)
- `TestSideWords.Proposition5At C CD CLa CH CE C6 C18 := ∀ … DataII … → ∃ DX : ℕ, DX ≤ CD·|T|·k²·logb p a ∧ ∀ G, G ∈ OpCl TT c0 (Submodule.span (KK O) …) → … → MemAt … G → NSConcl … DX G`.
- `MemAt` is supplied for every such G by `MemStep` (from `RestMEM`, via `restMEM_of_last`), so leaving it out of the paper's (ii) is correct.
- Two corrections: the quantifier order (D_X now comes before F^op), and the span (K-span, which makes the statement stronger, as in Lean). Item (i) was already correct.

### res:P7.S7.R41a.D3 (DEVIATION)
- `admitted := adm1 ∧ adm2 ∧ adm2b ∧ adm2c ∧ adm3 ∧ adm3b ∧ ArchimedeanSignatureMatching ∧ adm5 ∧ MinkowskiCounting ∧ adm6 ∧ adm7 ∧ adm8 ∧ adm11`. These are printed (A1), (A2), (A2b), (A2c), (A3), (A3b), (A4), (A5), (A5b), (A6), (A7), (A8), (A9).
- Clause checks:
  - (A1) `DworkLemma`: p ≠ 2 → (IntS (expS Ps) ↔ subst(X^p) σ(Ps) − p·Ps ∈ p·W[[X]]).
  - (A2) and (A2b): `ExtensionLocalCondition` and `ExtensionGeneratorCondition`, which give the Gaussian form. The BeProp conjunct repeats (A2c).
  - (A2c) `BeProp`.
  - (A3) `geC (coeff n (applyD (PI j I 0) (ThZA Θ))) 0`.
  - (A3b) `Kz j F ∈ FQ (j+1)`.
  - (A4): the c_K convention with 0⁻¹ = 0, the j+1 < m and j+1 = m cases, weights with `padicValNat p (wt x) ≤ dG j`, and the Hecke compatibility over edges of type i.
  - (A5): `∀ v, ∀ j < mm, ∃ u u'` of exact valuation 0, with `p^{−(n'_v/2)·volE}`; h_v = n'_v/2 on line 17.
  - (A5b) `MinkowskiCounting`.
  - (A6) `adm6`, with `∀ j ≤ X.mm`.
  - (A7) `adm7`.
  - (A8) `SelectionLemmas.adm3 ∧ ∀ v, ∀ F ∈ M, yv v F ∈ M`.
  - (A9) `LowAt j v 0`, with `PIv` = P^{(0)}_v, since ex(I,0,·) = 0.
- The only defect was the preamble range, which contradicted (A6).

### res:P8.S5.R06.L16 (DEVIATION)
- `VolPinAsm.DictC … : ∃ (c : X.B.I.Ginf) (Φ : StG w →* X.B.I.Ginf), DictProps t w F' L γw s c Φ`. The element is only in G(F_∞); Lean records no membership in N(u)_∞. The statement was weakened to G(F_∞). The printed proof constructs a rational unipotent x_n, which still proves the weaker statement.

### res:P8.S5.R11.L14 (DEVIATION)
- (i) matches `residue_le_height_nonprime`. (ii) and (iii) restate leaves (`localMass_le_genericMass_const_nine`, `mass_pairingClass_bounds`, `HTieLeaf.main`, `SnFam.existFam`, `familyRowWeightSumUnfoldingIdentity_proof`, `weightsFam_of`, `familyGroupSumFactorsRowWeightAmplitude`) that are about the tied local family structure (`LocFam`). The paper defines that structure and (M)...(P) only inside the proof of the later L7. A pointer sentence now opens the lemma.

### res:P8.S5.R11.L12 and res:P8.S5.R11.L8 (WRONG)
- `NGVanish.FormNGC`: for every w with `toPts w = ptPN t` and some representative, `OOt t = c • A.comp ((OO (ν (gamW X u u' w)) … (gamW X u u' w)).comp B)`. Here `RealObj.gamW u u' w := if h : ∃ γ, IsPtRep X u u' w γ then h.choose else 1`.
- The factorisation is proved only at the chosen representative. The paper's "for every representative" is not what Lean proves. It may hold mathematically, since the printed proof argues for any representative, but `formTransp_any` is applied in Lean only at `gamW`. Both statements were restricted to the representative chosen in L5 (iii). The printed proofs prove more, so they still cover the corrected statements.

### res:P8.S6.R06.L5 (WRONG)
- `S.Bridge.AmpIsBessel`, last conjunct: `ENNReal.ofReal (hsNormSq (A.J νR γ)) ≤ ENNReal.ofReal (K * b^(C*m^2)) * orbSqO (toBessel …) f p`.
- `orbSqO` takes the supremum over g with `IsPtRepO L γ g := g ∈ U(H) ∧ ZhatO k r L.z L.z' g = ptMat γ`, where `ZhatO … a b = (-1)^(r - b) * Zhat … a b`. `ThB.orbSq` (the paper's O_L of R14.D1) uses `IsPtRep`. The paper's (ii) therefore bounded by the wrong orbital norm.
- The corrected statement defines Ẑ_O and O^O inside the lemma. Step 2 of the printed proof already works with g_0 whose rotated pairing matrix equals M_p, so the proof matches the corrected statement.
- Outside this batch: the paragraph before L5 (line 113) uses Ẑ_O before it is defined. The input chain in the proof of R06 (L5, then R14) should be checked to confirm that R14 is stated with the rotated orbital norm.

## Notes outside the listed results (not edited)
- res:P7.S7.R40.L34: its operator T is not Lean's `TransportedAlt`. See L38.
- P8_S6_b line 113 (paragraph "Local Bessel data and rotated points"): Ẑ_O is used there before it is defined. It is now defined in L5 (ii).
- res:P7.S7.R33.L15 (P7_S7_f): its proof needs repair. See the Ledger after L25.
