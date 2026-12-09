# Statement audit, batch P11_b

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P11_S2_c.tex` (18 non-Ledger `res:` results: 17 core `L1`–`L16`, `R14` + 1 non-Ledger remark `P11.S2.R14.rem`; excludes the 8 `.ledger` remarks `P11.S2.R14.L4.ledger`, `L8.ledger`–`L13.ledger`, `L15.ledger`), `E:/Riemann Hypothesis/paper/tex/sections/P11_S2_d.tex` (8 non-Ledger `res:` results: `P11.S2.R17.L1`–`L7`, `P11.S2.R17`; excludes `rem:P11.S2.R17.ledger`), and `E:/Riemann Hypothesis/paper/tex/sections/P11_S2_e.tex` (14 non-Ledger `res:` results: `P11.S2.R25.D1`–`D4`, `P11.S2.R25.L1`–`L9`, `P11.S2.R25`; excludes `rem:P11.S2.R25.D1`, `rem:P11.S2.R25.ledger`, `rem:P11.S2.R25.formal`). Total: **40** non-Ledger `\label{res:...}` results (39 core theorem/lemma/definition items + 1 non-Ledger `res:` remark).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), queried through `rhq.py sig/src/file` and direct file reads.

Totals: **EXACT 33**, **DEVIATION 6**, **WRONG 1**, **NOT CHECKED 0**.
Statements corrected: **7** (`P11.S2.R14.L9`, `P11.S2.R14.L10`, `P11.S2.R14.rem`, `P11.S2.R17.L3`, `P11.S2.R17.L5`, `P11.S2.R17`, `P11.S2.R25.L8`), via edits in all three `.tex` files (`P11_S2_d.tex` includes a shared-preamble notation fix affecting `P11.S2.R17.L5` and `P11.S2.R17`~(b)).
Proofs needing repair: **none** (`needs_proof_repair = []`; `P11.S2.R14.L9`~(b) delegates to `P11.S2.R14.L9.ledger`, `P11.S2.R14.L10`'s proof already uses `H+\eta`, `P11.S2.R14.rem` has no proof, `P11.S2.R17.L3`'s proof already invokes naturality in $X$ and does not use $f$, `P11.S2.R17.L5`'s proof delegates Step~2 to `rem:P11.S2.R17.ledger`~(5), `P11.S2.R17`'s proof already covers (a)–(e) with their Lean declarations, and `P11.S2.R25.L8`'s proof and Ledger never use `(A8)`).

Edited files: `P11_S2_c.tex`, `P11_S2_d.tex`, `P11_S2_e.tex`. All three recompile cleanly under `build_section.py ... --name <key>_audit`:
- `P11_S2_c_audit`: 23 pages, undefined control sequences: 0, multiply defined labels: 0 (11 cross-file undefined references).
- `P11_S2_d_audit`: 17 pages, undefined control sequences: 0, multiply defined labels: 0 (17 cross-file undefined references).
- `P11_S2_e_audit`: 24 pages, undefined control sequences: 0, multiply defined labels: 0 (3 cross-file undefined references).

Backups of the three files prior to edits: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P11_b/*.orig`.

Verdict rubric: **EXACT** = matches the cited Lean root(s), or prints a strictly stronger / unbundled form proved in print (including discharging published Lean hypotheses from Appendix A). **DEVIATION** = differs from the first Lean root (e.g., missing shared type equality, missing linearity/naturality hypothesis, wrong `s=1` special case in shared notation, omitted downstream/neighbouring roots under fault (c), or excess unused hypothesis) while remaining mathematically true (or true modulo the stated convention). **WRONG** = false, ill-defined on part of its range, or contradicted by Lean (including misattributed theorem citations).

## 1. Table

### P11_S2_c

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S2.R14.L1 | `GlobalTheory.BKGal.IsGood` | EXACT | matches `IsGood`, `TameType`, `PiSys`, `Numerics`; uses $\Sigma'\subset\mathbb Z/e$ and `(G1)–(G3)` cleanly | none |
| P11.S2.R14.L2 | `GlobalTheory.T.maxFrobeniusOrbitLengthDiff_bounds_zmod` | EXACT | matches `maxFrobeniusOrbitLengthDiff_bounds_zmod` and `4 * rPrime ≤ N^2` bound | none |
| P11.S2.R14.L3 | `GlobalTheory.T.numerical_conditions_theorem_T_large_prime` | EXACT | matches `numerical_conditions_theorem_T_large_prime`, using `\mathsf p` instead of `C.1` letter `r` | none |
| P11.S2.R14.L4 | `GlobalTheory.T.exists_tameField_goodLattice_potentiallyCrystalline` | EXACT | matches `exists_tameField_goodLattice_potentiallyCrystalline`; `K'_0 \subset B` $G$-stability and `Nat.Coprime (orderOf χ) l` conventions documented in `P11.S2.R14.rem`~(b)–(c) | none |
| P11.S2.R14.L5 | `GlobalTheory.T.exists_coeffField_containsUnramifiedWitt_tameDescent` | EXACT | combines `exists_coeffField_containsUnramifiedWitt_tameDescent` and `theoremT_descend_smaller_coefficients` | none |
| P11.S2.R14.L6 | `GlobalTheory.BK.PhiMod` | EXACT | matches `PhiMod`, `Hom`, `BKDat`, `BKHom`, `Descent`, `IsExactTriple`, `IsOfType`, `jumps`, `filL`, `xiMat`, `nabla`, `conn`, `zeta`, `Mon`, `Man`, `Lc`, `Y`, `Y'`, `Z`, `Zl`, `chars`, `A`, `S`, `E`, `Rpi` | none |
| P11.S2.R14.L7 | `GlobalTheory.BKGal.Pack` | EXACT | matches `Pack`, `GalDat`, `Ident`, `IsBK`, `IsCrisCmp`, `IsGalDesc`, `IsHoriz`, `IsCrisVal`, `IsPotential`, `ClassOf`, `IsCobOf`, `IsMapOf` | none |
| P11.S2.R14.L8 | `GlobalTheory.T.exists_breuilKisinModule_tameDescent_goodLattice` | EXACT | matches `exists_breuilKisinModule_tameDescent_goodLattice` (discharging `BhattScholzeCrystallineLattices` in `rem`/`R01a`) | none |
| P11.S2.R14.L9 | `GlobalTheory.T.isGoodLattice_kernel_of_surjection_goodLattice` | DEVIATION | in (b), `latticeHom_lifts_breuilKisinDescentHom` takes realisations `P₁, P₂` of the same type `(η, H)`, whereas printed (b) omitted `"of the same type $(\eta,H)$"` (and `BKHom` in `L6` has independent `(η,H)`, `(η',H')`) | added `"of the same type $(\eta,H)$"` to (b) (which (c) inherits via `"as in (b)"`) |
| P11.S2.R14.L10 | `GlobalTheory.T.exists_frobeniusPotential_cocycle_class` | DEVIATION | preamble omitted the type `(\eta, H)`, whereas `exists_frobeniusPotential_cocycle_class` ((a)–(d)) binds `(η H : ℕ) (D : BKDat ... η H)` and `tame_breuil_kisin_datum_exists` ((e)) requires `D₁, D₂` of the same type `(η, H)` | added `", both of type $(\eta,H)$"` to the preamble sentence |
| P11.S2.R14.L11 | `GlobalTheory.T.cokernel_latticeMap_killed_by_prime_pow` | EXACT | matches `cokernel_latticeMap_killed_by_prime_pow` / `RepresentationBounds.Stmt` and `eW N r = 2*(N-1)*r` | none |
| P11.S2.R14.L12 | `GlobalTheory.T.crystalline_class_from_monodromy_kernel_element` | EXACT | matches `crystalline_class_from_monodromy_kernel_element` | none |
| P11.S2.R14.L13 | `GlobalTheory.T.breuilKisinDescent_monodromy_image_valuation` | EXACT | matches all clauses (a)–(k) across `breuilKisinDescent_monodromy_image_valuation`, `lift_image_eulerE_invariants_quotient`, and companion roots | none |
| P11.S2.R14.L14 | `GlobalTheory.T.liftingTheorem_phiModules_exact_triple` | EXACT | matches `liftingTheorem_phiModules_exact_triple` / `ConductorExponents.Lifting` (`eW`, `eL`, `c₁`, `c₂`, `kExp`) | none |
| P11.S2.R14.L15 | `GlobalTheory.T.galoisClass_of_monodromy_eq_zero` | EXACT | matches `galoisClass_of_monodromy_eq_zero` | none |
| P11.S2.R14.L16 | `GlobalTheory.T.lift_surjection_good_crystalline_lattices` | EXACT | matches `lift_surjection_good_crystalline_lattices` (`7*(N*r + η*(N + r))`) | none |
| P11.S2.R14 | `GlobalTheory.T.crystallinePeriodBound_all_constant_ge_forty` | EXACT | matches `crystallinePeriodBound_all_constant_ge_forty` / `Conclusion2` / `thmT`, discharging published Appendix A inputs (`A.10.6`, `A.10.8`, `A.11.1`) | none |
| P11.S2.R14.rem | (remark on `R14`) | WRONG | (a) cited `\cref{res:A.10.8}` at the end of the list of five hypotheses, misattributing local Tate duality (`LocalTateDualityK`) and the local Euler characteristic formula (`LocalEulerCharK`) to `A.10.8` instead of `A.11.1` | placed `(\cref{res:A.10.8})` after Fontaine's theory of $B_{\mathrm{cris}}$ and the local Bloch--Kato theory, and cited `(\cref{res:A.11.1})` for local Tate duality and the local Euler characteristic formula |

### P11_S2_d

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S2.R17.L1 | `GlobalTheory.T.blochKatoLocal_all_of_tateDuality_eulerChar` | EXACT | matches `blochKatoLocal_all_of_tateDuality_eulerChar` / `LocalSituation.Conclusion5` / `bkAll` ((BK1)–(BK5)) | none |
| P11.S2.R17.L2 | `GlobalTheory.T.local_absorption_length_bound_of_blochKato` | EXACT | combines `local_absorption_length_bound_of_blochKato` / `Conclusion1`, `Conclusion2` (`V = X, \chi = 1` without loss of generality, noted in proof) | none |
| P11.S2.R17.L3 | `GlobalTheory.AdmFinite.adm_eq_H1fX` | DEVIATION | in (i), `$f\colon X\to X'$` omitted `\cO`-linearity (`f : X →ₗ[O] X'`) and reused `C.1` letter `f`; `"In particular"` stated `$H^1(\Lambda)\otimes X\cong H^1(\Lambda\otimes X)$` without naturality in $X$ (`tensAmb_lTensor`/`toAmb_coefH1_eq_coefAmb_toAmb`), though `L3`'s proof invokes naturality in $X$ | replaced `f` with `$\cO$-linear map $\mathsf f\colon X\to X'$` in (i), and specified `"an isomorphism $H^1(\Lambda)\otimes X\cong H^1(\Lambda\otimes X)$ natural in the finite $\cO$-module $X$"` |
| P11.S2.R17.L4 | `GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar` | EXACT | matches `tableLineDegreeTwo.TopTheoremLocal` / `TopCore` / `TopHyp` / `IsAdmCoc` | none |
| P11.S2.R17.L5 | `GlobalTheory.T.crystalline_extension_class_bound` | DEVIATION | shared preamble before `L1` defined `\varphi(\pi)=(1+\pi)^\ell-1=\pi\mathsf Q`, which holds only for `s=1`; Lean `LocWach.Q` is `\varphi^{s-1}(\mathsf q_0)`, used in `WClauses` (`\mathrm W(M_0, h_0)`) for arbitrary good triples `(\mathcal K, s, \mathcal L)` (needed by `L5` and `R17`~(b), including `\ell=2` with `s\ge2`) | corrected the shared preamble before `L1` to `$\varphi(\pi)=(1+\pi)^\ell-1=\pi\mathsf q_0$, $\mathsf Q=\varphi^{s-1}(\mathsf q_0)$` |
| P11.S2.R17.L6 | `GlobalTheory.T.weight_good_reduction_at_prime` | EXACT | matches `weight_good_reduction_at_prime` / `LocalSituation.TBeAt` / `twist_torsion_facts` | none |
| P11.S2.R17.L7 | `GlobalTheory.T.localBlochKatoCondition_of_wachModules` | EXACT | matches `localBlochKatoCondition_of_wachModules` (`Conclusion4`, `WAll`, `CrysOnCond`, `FontaineAtPlacesOverL`, `JointConditionTameBound`, `admTB`) and `GoodCoef` (`\operatorname{lcm}(\ell, N_E)`) | none |
| P11.S2.R17 | `GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar` | DEVIATION | fault (c): the first root `blochKatoTop_of_localTateDuality_eulerChar` formalizes only part (a) (`tableLineDegreeTwo.aux₃`), while parts (b)–(e) are formalized by the subsequent declarations in `\Lean{...}` (`theorem_tb_of_local_blochKato_duality_euler`, `blochKatoLocal_all_of_tateDuality_eulerChar`, `local_absorption_length_bound_of_blochKato`, `admBK_loc_of_blochKato_tateDuality_euler`, `bloch_kato_annihilators_of`, `admTB`) | added clarifying parenthetical note at the end of `R17` stating that the first declaration in `\Lean{...}` formalizes (a) and the remaining declarations formalize (b) to (e) |

### P11_S2_e

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S2.R25.D1 | `Formalism.BasicNotions.Loc.FinExt` | EXACT | matches `FinExt`, `Good`, `PeriodData`, `Dcris`, `IsCrys`, `DdRE`, `FildR`, `multV`, `deep`, `LatHom`, `latticeFiniteCocycles`, `IsSESLat`, `lenOl` (`ImF` vs `Z^1_f \cap ImF` noted in statement) | none |
| P11.S2.R25.D2 | `Formalism.BasicNotions.LetA` | EXACT | matches `LetA`, `letE`, `LocWach` (`Q = \varphi^{s-1}(q)`, `X = \varphi^{s-1}(let\pi)`), `LocHW`, `LocFon`, `LocCmpT`, `EtTie`, `CmpTie`, `LocAinf` | none |
| P11.S2.R25.D3 | `Formalism.MainNotions.DeltaInvariantLattices.wachRingRelations` | EXACT | matches `wachRingRelations`, `Eat`, `NcS`, `PiNS`, `LamPS`, `InvS`, `JCl`, `JZ`, `sigA`, `rhoA`, `kapA`, `ycA`, `YA`, `expLift` | none |
| P11.S2.R25.D4 | `Formalism.MainNotions.ElementDenominator.adm1` | EXACT | combines `adm1` (`DeltaInvariantLatticeCriterion`: `WachLatticeFree`, `P2W`–`P9W`, `WachCharacterisationLattice`), `adm2` (`Prop2W`), `HerrClassNaturalExtension` (`ClNat`, `ClKNatG`, `coreHerrExt`, `coreHerrExtΔ`), `adm3` (`WachLatticeLengthLemma`), `coreDesc` (`CaseB`), `H1fGeneratorBoundAll` (`GoodCoeffs`), `FontaineRegularity`, `FontaineStrictExact`, `CrystallineRestrictionToExtension`, `FontExAll`, `DdRFull`, `DiRank` | none |
| P11.S2.R25.L1 | `Formalism.IrreducibleCountingLemmas.WindowSums.colength_bound_two_layers` | EXACT | matches `colength_bound_two_layers` / `ColengthTwoStep` | none |
| P11.S2.R25.L2 | `Formalism.MainNotions.ElementDenominator.CongruenceModules.Ynum` | EXACT | matches `Ynum` and `valuationSumBound` (`\log_\ell 0 := 0` matches `Real.logb 0 = 0`) | none |
| P11.S2.R25.L3 | `Formalism.MainNotions.N.Ln34.generator_bound_of_hypotheses` | EXACT | matches `generator_bound_of_hypotheses` (`(A6)`, `(A7)`) | none |
| P11.S2.R25.L4 | `Formalism.MainNotions.N.Ln34.lift_bound_of_hypotheses` | EXACT | matches `lift_bound_of_hypotheses` (`(A5)` Case B, `(A7)`, `(A9)`) | none |
| P11.S2.R25.L5 | `Formalism.MainNotions.N.Ln34.quotient_jumps_subset` | EXACT | combines `quotient_jumps_subset`, `normA_holds`, `uniformiser_ring_of_hypotheses` (`(A7)`, `(A8)`, `(A1)`) | none |
| P11.S2.R25.L6 | `Formalism.MainNotions.N.Ln34.w_pf` | EXACT | combines `w_pf`, `kerlam2_pf`, `ninlam_pf`, `gradNCondition`, `frobPiNCondition`, `gamPiCondition`, `OneGenPf.onegen_pf`, `ExtPf.ext_pf` (`(A1)`, `(A4)`, `(A7)`, `(A8)`, `(E)`, Fontaine data in `(S7)`) | none |
| P11.S2.R25.L7 | `Formalism.MainNotions.N.Ln34.splitR_of_steps` | EXACT | matches `splitR_of_steps` | none |
| P11.S2.R25.L8 | `Formalism.MainNotions.N.Ln34.univlink_pf` | DEVIATION | excess hypothesis `(A8)`: `L8` assumed `(A1) to (A4), (A7), (A8), (dR) and (Di)`, whereas `univlink_pf` (`UnivLinkStep`) and its `(U1)–(U8)` ingredients use only `(A1)–(A4), (A7), (dR), (Di)` and Fontaine/comparison data (`(A8)`/`adm11` is used only in `L5` `QuotStep` -> `L9`, and was already omitted in `rem:P11.S2.R25.ledger`) | removed `, (A8)` from `L8`'s hypothesis list |
| P11.S2.R25.L9 | `Formalism.MainNotions.N.Ln34.killR_of_steps` | EXACT | matches `killR_of_steps` (invoking `L5`, `L7`, `L8`; `(A8)` is genuinely used via `L5`) | none |
| P11.S2.R25 | `Formalism.MainNotions.N.Ln34.integrality_from_metric_of_large_constant` | EXACT | matches `integrality_from_metric_of_large_constant` (`Adm1 -> Conclusion1`); strictly stronger because unused clauses of `Adm1` are omitted (as documented in `rem:P11.S2.R25.formal`) | none |

---

## 2. Details: DEVIATION / WRONG

### P11.S2.R14.L9 (missing same-type hypothesis `(η, H)` in (b))

First root `GlobalTheory.T.isGoodLattice_kernel_of_surjection_goodLattice` (`IsGoodLatticeKernelOfSurjectionGoodLatticeStatement.lean:10-12`, part (a)); part (b) root `GlobalTheory.T.latticeHom_lifts_breuilKisinDescentHom` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/LatticeHomLiftsBreuilKisinDescentHomStatement.lean:10-12`):

```lean
theorem _root_.GlobalTheory.T.latticeHom_lifts_breuilKisinDescentHom : GlobalTheory.Published.BhattScholzeCrystallineLattices → ∀ (l : ℕ) [Fact l.Prime] (a e : ℕ) [NeZero a] [NeZero e] (ϖ : PiSys l e) (LL : FinExt l) [HasUnr a LL] [TameDescentExponentData ↥LL.1 l e a] (η H : ℕ) (T₁ T₂ : QLat LL) (P₁ : Pack a ϖ η H T₁) (P₂ : Pack a ϖ η H T₂) (f : LatHom T₁.L T₂.L), ∃ F : BKHom P₁.D P₂.D, IsMapOf P₁.R.I P₂.R.I f F.toHom
```

Printed (b) omitted that `D, D'` must have the same type `(\eta, H)` (while `BKHom` in `L6` has separate `(\eta, H)` and `(\eta', H')`). Added `"of the same type $(\eta,H)$"` in `P11_S2_c.tex:275`; (c) refers back to (b) (`"as in (b)"`), while `isExactTriple_breuilKisin_of_shortExactLattices` works on general `PhiMod`.

### P11.S2.R14.L10 (missing type `(\eta, H)` in preamble)

First root `GlobalTheory.T.exists_frobeniusPotential_cocycle_class` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFrobeniusPotentialCocycleClassStatement.lean:10-12`) and `(e)` root `GlobalTheory.T.tame_breuil_kisin_datum_exists` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/TameBreuilKisinDatumExistsStatement.lean:10-12`):

```lean
theorem _root_.GlobalTheory.T.exists_frobeniusPotential_cocycle_class : ∀ ... (η H : ℕ) (D : BKDat O K l e a ι η H) (T : LocLat (Gl l) ℚ_[l] K O) (R : GalDat t ϖ (sQ l) D T), ...
theorem _root_.GlobalTheory.T.tame_breuil_kisin_datum_exists : ∀ ... (η H : ℕ) (D₁ : BKDat O K l e a ι η H) (D₂ : BKDat O K l e a κ η H) ... (f : LatHom T₁.L T₂.L) (F : BKHom D₁ D₂), IsMapOf R₁.I R₂.I f F.toHom → ∀ y c, R₁.ClassOf y c → R₂.ClassOf (F.app y) (f.post c)
```

Printed `L10` said `"Let $D$ realise $T$ and $D'$ realise $T'$."`, omitting `(\eta, H)` (used for `Y`, periods, and the shared type `(η, H)` of `D₁, D₂` in (e)). Added `", both of type $(\eta,H)$"` in `P11_S2_c.tex:296`.

### P11.S2.R14.rem (WRONG: misattributed Appendix A citation)

Target theorem `GlobalTheory.T.crystallinePeriodBound_all_constant_ge_forty` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CrystallinePeriodBoundAllConstantGeFortyStatement.lean:11-13`):

```lean
theorem _root_.GlobalTheory.T.crystallinePeriodBound_all_constant_ge_forty : GlobalTheory.Published.BhattScholzeIntegral → GlobalTheory.Published.FontaineBcris → GlobalTheory.Published.BlochKatoLocal → Formalism.GaloisCohomology.LocalTateDualityK → Formalism.GaloisCohomology.LocalEulerCharK → ∀ (D : D7) (HW : HWOf D.loc) (F : FonOf D.loc D.locA HW) (Cm : CmpOf D.loc D.locA HW F), ∀ C : ℕ, 40 ≤ C → ElementDenominator.Conclusion2 D C
```

Printed `P11.S2.R14.rem`~(a) (`P11_S2_c.tex:635`) put `(\cref{res:A.10.8})` only after `"and the local Euler characteristic formula"`, misattributing `LocalTateDualityK` and `LocalEulerCharK` to `A.10.8` instead of `A.11.1` (cf. `P11_S2_d.tex:18`). Fixed `P11_S2_c.tex:635` to cite `\cref{res:A.10.8}` for Fontaine's theory of $B_{\mathrm{cris}}$ and local Bloch--Kato theory, and `\cref{res:A.11.1}` for local Tate duality and the local Euler characteristic formula.

### P11.S2.R17.L3 (missing `\cO`-linearity, `C.1` letter `f`, missing naturality in `X`)

First root `GlobalTheory.AdmFinite.adm_eq_H1fX` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ToAmbCoefH1EqCoefAmbToAmb.lean:234-253`), calling `subset_of_bound` (`lines 168-217`), `toAmb_coefH1_eq_coefAmb_toAmb` and `tensAmb_lTensor` (`lines 152-166`), and `mem_range_of_bound` (`lines 85-124`):

```lean
theorem tensAmb_lTensor ... (f : X →ₗ[O] X') (y : H1tw L χ ⊗[O] X) :
    tensAmb L χ X' (f.lTensor _ y) = coefAmb χ (latRep L) f (tensAmb L χ X y)
theorem adm_eq_H1fX ...
    (hT : ∀ (X : Type) [AddCommGroup X] [Module O X] [Finite X], TensIso Γ.T₀.L Γ.χ₁ X)
    (hmap : ∀ (X : Type) ... (X' : Type) ... (f : X →ₗ[O] X') (c : H1 (twCoef Γ.W₀ Γ.χ₁ X) ⊤), ...)
    (hk : ∀ (s : ℕ) (c : Fin s → H1 (twCoef Γ.W₀ Γ.χ₁ (resK Γ)) ⊤), ...) ...
```

Printed `L3` wrote `"for $f\colon X\to X'$"` (omitting `\cO`-linearity and reusing `C.1` letter `f`) and `"with $H^1(\Lambda)\otimes X\cong H^1(\Lambda\otimes X)$ for all finite $X$"` (omitting naturality in $X$, even though `L3`'s proof invokes naturality in $X$). Fixed both in `P11_S2_d.tex:70`. Note also that printed (iii) retains `"if $\cO/\varpi$ is finite"` (matching `mem_range_of_bound` and `L3`'s proof, stronger than `subset_of_bound`/`adm_eq_H1fX` which omit that guard inside `hk`).

### P11.S2.R17.L5 (shared preamble `\varphi(\pi)=\pi\mathsf Q` valid only for `s=1`)

First root `GlobalTheory.T.crystalline_extension_class_bound` (`CrystallineExtensionClassBoundStatement.lean:9-11`), concluding `LocalSituation.Conclusion4` / `TBat` with `LocalSituation.HypW` / `LocalSituation.WClauses` (`Formalism/SharpRestriction/LevelLetterCocycles/LocalSituation.lean:141-154`):

```lean
def WClauses (Y : LocLat S.G S.Qp S.LL S.O) (M0 h0 : ℕ) (N : Submodule (LetA S.O S.n) (S.W.DD Y)) : Prop :=
  NBasis S E Y N ∧
  (∀ x ∈ N, S.W.Q ^ M0 • S.W.φD Y x ∈ N) ∧
  (∀ y ∈ N, S.W.Q ^ h0 • y ∈ phiSpan S Y N) ∧ ...
```

where `LocWach.Q` (`Formalism/SharpRestriction/LevelLetterCocycles/DataNLoc.lean:331-335`) is `(W.φA ^ (W.s - 1)) W.q`. The shared preamble (`P11_S2_d.tex:16`) defined `\varphi(\pi)=(1+\pi)^\ell-1=\pi\mathsf Q`, which holds only when `s = 1`, whereas `L5` (and `R17`~(b)) holds for every good triple `(\mathcal K, s, \mathcal L)` (including `\ell=2`, `s\ge 2`). Fixed `P11_S2_d.tex:16` to `$\varphi(\pi)=(1+\pi)^\ell-1=\pi\mathsf q_0$, $\mathsf Q=\varphi^{s-1}(\mathsf q_0)$` (matching `P11_S2_e.tex:38`).

### P11.S2.R17 (fault (c): first Lean root formalizes only part (a))

First root `GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/BlochKatoTopOfLocalTateDualityEulerCharStatement.lean:8-10`):

```lean
theorem _root_.GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar : GlobalTheory.Published.BlochKatoLocal → Formalism.GaloisCohomology.LocalTateDualityK → Formalism.GaloisCohomology.LocalEulerCharK → ∀ (D : D7) (HW : HWOf D.loc) (F : FonOf D.loc D.locA HW) (Cm : CmpOf D.loc D.locA HW F), tableLineDegreeTwo.aux₃ D HW F
```

`tableLineDegreeTwo.aux₃` asserts only part (a) (Theorem TOP). Parts (b)–(e) are formalized by the remaining declarations listed in `\Lean{...}` (including `theorem_tb_of_local_blochKato_duality_euler` for (b), `blochKatoLocal_all_of_tateDuality_eulerChar` for (c), `local_absorption_length_bound_of_blochKato` for (d), and `bloch_kato_annihilators_of`, `admBK_loc_of_blochKato_tateDuality_euler`, `admTB` for (e)). Added a clarifying sentence at the end of `R17` (`P11_S2_d.tex:210`) specifying this division.

### P11.S2.R25.L8 (excess hypothesis `(A8)`)

First root `Formalism.MainNotions.N.Ln34.univlink_pf` (`Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/UnivLinkPf.lean:23-78`), called in `Formalism.MainNotions.N.Ln34.local_theorem_of_leaf_lemmas` (`LocalTheoremOfLeafLemmas.lean:24-39`):

```lean
theorem univlink_pf : UnivLinkStep
-- UnivLinkStep : ... → HerrClassMapsLocal D HW Fo → dvdR → invLiftR D HW → classMapR D HW →
--   frameR D HW → modelFR D HW → u1R D HW → kapPiR D HW → u2R D HW →
--   DownSlotProposition D HW → UpSlotProposition D HW → MixedSlotProposition D HW → univR D HW
```

Inspection of `LocalTheoremOfLeafLemmas.lean:24-39`, `UnivLinkPf.lean`, `ClassMapPf.lean:227-246`, and all leaf proofs in `Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/` confirms that `univlink_pf` and `(U1)–(U8)` use only `(A1)–(A4)`, `(A7)`, `(dR)`, `(Di)`, and the Fontaine and comparison data; `(A8)` (`adm11` = `FontaineStrictExact`, `hA.2^11.1`) is used only in `QuotStep` (`L5`, `LocalTheoremOfLeafLemmas.lean:33`) for `L9`, and was already omitted in `rem:P11.S2.R25.ledger`. Removed `, (A8)` from `P11_S2_e.tex:301`.

---

## 3. Convention, totality & `C.1` fixed-letter checks

- **`C.1` fixed letters (`x, \varepsilon, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j`)**:
  - Fixed `f \mapsto \mathsf f` in `P11.S2.R17.L3` (`P11_S2_d.tex:70`).
  - Remaining occurrences of `C.1` letters: `P11_S2_c.tex` uses `\frac{d}{dX}` (`L6`) and `\mathfrak b, \mathfrak b_0` (`L7`) cleanly; `P11_S2_d.tex` uses `t = D.R.t` in `L7` (its global fixed `C.1` meaning) and uses sans-serif `\mathsf{a,b,d,j,k,n,r,t,u,x}` in statements (note `L1`'s proof line 36 uses `f\colon V\to V'` locally inside the proof, outside statement scope); `P11_S2_e.tex` explicitly declares its sans-serif local integers `\mathsf{r,S,z,m,h,h',b_\tau,n,e,s,M}` and restricts plain `C.1` letters inside `D1`–`D4` and `L3`–`L9` to dummy variables (`a,k,x,n,m,u,r`) or `y_1,y_2`, reserving lowercase `t` for formal power-series variables `\mathcal L[[t]]`.
- **Totality conventions**:
  - `P11.S2.R14.L4` / `R14.rem`~(c): documents `Nat.Coprime (orderOf \chi) \ell` (`\operatorname{ord}\chi=0` for infinite order).
  - `P11_S2_d.tex` notation preamble: states `v_\ell(0)=0` (`padicValNat 0 = 0`).
  - `P11_S2_e.tex` chunk conventions & `P11.S2.R25`: states `\log_\ell 0 := 0` (`Real.logb_zero`) and `\len_\cO M = \infty` when not of finite length (`Module.length`).
