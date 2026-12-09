# Statement audit, batch P13_e

Files audited:
- `paper/tex/sections/P13_S4_j.tex` (21 numbered results: `P13.S4.R43.L1` to `P13.S4.R43.L20`, `P13.S4.R43`; Ledger remarks excluded)
- `paper/tex/sections/P13_S5_a.tex` (20 numbered results: `P13.S5.R05.D1` to `P13.S5.R05.D5`, `P13.S5.R05.L1` to `P13.S5.R05.L14`, `P13.S5.R05`; Ledger remarks excluded)
- `paper/tex/sections/P13_S5_b.tex` (5 numbered results: `P13.S5.R06`, `P13.S5.R13.L1` to `P13.S5.R13.L3`, `P13.S5.R13`; Ledger remark excluded)

Source of truth: read-only Lean 4 archive at `lean-archive/lean/src` (inspected via `rhq.py sig/src` and direct `.lean` reads), unfolding all definitions, structures, and conventions (`blueprint.md` C.1 and W1–W12). Pre-audit backups are saved in `paper/tex/build/scratch_audit_P13_e/*.orig.tex`.

Totals: **46** results audited; **42 EXACT** (including **7** `EXACT (stronger)` forms whose extra strength is proved in the printed text or explicitly recorded); **4 DEVIATION** (`P13.S4.R43.L8`, `P13.S5.R05.D4`, `P13.S5.R06`, `P13.S5.R13.L1`); **0 WRONG**; **4** statements corrected; **1** result in `needs_proof_repair` (`P13.S4.R43.L8`, with a new Ledger remark `rem:P13.S4.R43.L8.ledger` added after its proof).

Build results after the final edit (`paper/tex/build_section.py --name <key>_audit`):
- `P13_S4_j_audit`: OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 2pt), 3 undefined references (`res:A.9.7`, `res:A.9.11` — external).
- `P13_S5_a_audit`: OK, 29 pages, 0 undefined control sequences, 0 multiply defined labels, 5 pre-existing overfull boxes > 10pt (max 36pt; 0 on edited lines), 31 undefined references (all external: `res:A.4.5`–`4.7`, `res:P3.S4.R03`, `res:P6.*`, `res:P13.S5.R06/R11/R12/R13`, `res:P14.S4.R14`).
- `P13_S5_b_audit`: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt), 33 undefined references (all external: `res:A.*`, `res:P3.*`, `res:P4.*`, `res:P6.*`, `res:P13.S1.*`, `res:P13.S5.R05*`, `res:P13.S5.R11`, `res:P14.S2.*`).

## 1. Summary table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S4.R43.L1 | `ReciprocityTheory.ChartRestriction.G.Geo.Tor.Germ.FGLaw` | EXACT | Clauses `(a)`–`(h)` match `FGLaw`, `mapF`, `gmF`, `IsHomF`, `lin`, `linPart`, `OAct`, `IsCh`, `dl`, `mulF`, `QF`, `FH`, `HasLen`, `IsEigBasis`, `EigB`, `res`, `HasAF`. Local sans-serif notation declared at start (`L1`–`R43`). | none |
| P13.S4.R43.L2 | `ReciprocityTheory.ChartRestriction.G.Geo.Tor.JetR` | EXACT | Matches `JetR`, `jetTruncR`, `jetZeroR`, `substJ`, `jetPt`, `IsChartJ`, `RingAct`, `ChartActs`. | none |
| P13.S4.R43.L3 | `ReciprocityTheory.ChartRestriction.G.Out.PolAV` | EXACT | Matches `PolAV`, `KTriv`, `RosatiAdj`, `PolAV.OAct`, `DegPre`, `DegData`, `PsiIn`, `OAct`, `GtCoord`, `UnifPre`, `OLinear`, `TorusEndOf`. `E` identified with a Dedekind domain of characteristic `0` free of finite rank over `Z` in `(e)`. | none |
| P13.S4.R43.L4 | `ReciprocityTheory.ChartRestriction.G.Pdiv.AvDefs.sig` | EXACT | Matches `sig`, `Place`, `Place.bar`, `Place.n`, `PlaceU`, `tauExt`, `Emb`, `HasVd`. | none |
| P13.S4.R43.L5 | `ReciprocityTheory.PGsh.Be2.nEval` | EXACT | Matches `nEval`, `nv`, `Fam`, `NilChart`, `Reads`, `SplitEx`, `ExtSer`. Explicitly declares `nEval = 0` off nilpotents (never used below). | none |
| P13.S4.R43.L6 | `ReciprocityTheory.PGsh.Up.HodgeTateSetting` | EXACT | Matches `HodgeTateSetting`, `HodgeTateDatum`, `HopfOrder`, `augIdeal`, `sqIdeal`, `sigE`, `LinDat`. `O_C` identified with `{y : |y| <= 1}` via `L1(f)`. | none |
| P13.S4.R43.L7 | `GlobalTheory.T.formalGroupLaw_jacobian_extension_changeCoeff` | EXACT | Matches first root (`changeCoeff_law_lin_extSer`) and `formalGroupAction_linearPart_ringHom` (`linPart_act_ringHom`). | none |
| P13.S4.R43.L8 | `GlobalTheory.ChF.padicInt_algebra_of_isAdicComplete_and_matrix_unique` | DEVIATION | Printed statement omitted both the hypothesis `p` prime (`[Fact p.Prime]`) and the entire second conjunct of the theorem (`∀ [Algebra ℤ_[p] O] (n : ℕ) (f : ℤ_[p] →+* Matrix (Fin n) (Fin n) O) (c : ℤ_[p]), f c = algebraMap ℤ_[p] O c • 1`). | Added `Let p be a prime`, structured into `(a)` and `(b)`, added `(b)` (uniqueness/scalarity of `Z_p -> M_n(O)`), added `rem:P13.S4.R43.L8.ledger`, and updated `rem:P13.S4.R43.ledger`. **Needs proof repair.** |
| P13.S4.R43.L9 | `GlobalTheory.exists_series_of_natural_on_nilpotent` | EXACT (stronger) | Lean explicitly hypothesises three standard properties of `nEval`; the printed proof notes this and discharges all three directly from the polynomial evaluation definition in `L5`. | none |
| P13.S4.R43.L10 | `GlobalTheory.T.exists_nilChart_reads_of_isChartJ` | EXACT | `(a)`–`(c)` match `exists_nilChart_reads_of_isChartJ`, `exists_nilpotentGroupChart_smooth_commGroup`, `exists_powerSeries_reading_groupHom_nilpotentCharts`. | none |
| P13.S4.R43.L11 | `GlobalTheory.exists_oAct_int` | EXACT | Matches `exists_oAct_int` (cube theorem cited via `A.9.7` and noted in proof). | none |
| P13.S4.R43.L12 | `GlobalTheory.T.uniformization_split_formal_group_law_equivariant` | EXACT | Hypotheses and equivariant split-extension conclusion match `uniformization_split_formal_group_law_equivariant`. | none |
| P13.S4.R43.L13 | `GlobalTheory.FormalTorsion.fhSt` | EXACT | Matches `fhSt` / `FHSt` (`IsLocalHom`, `¬ IsUnit p`, `Free`, `Finite`, `IsReduced`, separation -> `FH`). | none |
| P13.S4.R43.L14 | `GlobalTheory.T.exists_hodgeTateDatum_polarisedAbelian_characters` | EXACT | Matches `exists_hodgeTateDatum_polarisedAbelian_characters` (`U` = Lean `S`, `[Algebra ℤ_[p] O]` explicit). | none |
| P13.S4.R43.L15 | `GlobalTheory.T.exists_linearData_of_split_formalGroup_extension` | EXACT | Matches `exists_linearData_of_split_formalGroup_extension` (`H'.P = 0 ∧ H'.PL = 0` included in `LinDat`). | none |
| P13.S4.R43.L16 | `ReciprocityTheory.PGsh.Up.ht_cp_surj` | EXACT | Exact match (`ht_cp_surj`; proof notes `E^T = -E` unused). | none |
| P13.S4.R43.L17 | `GlobalTheory.T.linearData_hodgeTate_inclusion` | EXACT | Matches `linearData_hodgeTate_inclusion`. | none |
| P13.S4.R43.L18 | `GlobalTheory.T.colength_bound_split_place_linear_data` | EXACT | Matches `colength_bound_split_place_linear_data`. | none |
| P13.S4.R43.L19 | `GlobalTheory.T.linearData_unramified_length_bound` | EXACT | Matches `linearData_unramified_length_bound` (notes `IsLocalRing O_C`). | none |
| P13.S4.R43.L20 | *(none; shared steps of `hodgeTate_inclusion_chart`, `colength_bound_split_place_chart`, `unramified_companion_chart_characters`)* | EXACT | Matches the shared reduction constructed identically inside the three top-level proofs of `R43`. | none |
| P13.S4.R43 | `GlobalTheory.ChF.hodgeTate_inclusion_chart` (+ `colength_bound_split_place_chart`, `unramified_companion_chart_characters`) | EXACT | `(a)`–`(c)` match `HTFSt`, `AvFSt`, `UpFSt`; proof notes the determinant hypothesis in `(c)` is unused in the construction. | none |
| P13.S5.R05.D1 | `GlobalTheory.CMVal.IsCMType` | EXACT | Matches `IsCMType`, `UnramFin`, `IsFieldData`, `Splits`, `expIn`, `IsBaseCond`, `IsFinSetSplitPlacesCoprimeConductor`, `condQ`, `orderC`, `hatO`, `hatOUnits`, `lattice`, `PicO`, `modUnits`, `modF`, `OF`. | none |
| P13.S5.R05.D2 | `Formalism.L2.Host.hcharSub` | EXACT | Matches `hcharSub`, `HChar`, `finPart`, `infPart`, `IsUnitary`, `TrivOnF`, `LevelLe`, `ExpAt`, `lamF`, `HasInf`, `IsValChar`, `IsPicChar`, `conjChar`, `eulerFactor`, `IsHeckeL`. | none |
| P13.S5.R05.D3 | `GlobalTheory.CMVal.term` | EXACT | Matches `term`, `IsLatSum`, `IsClassTerm`, `IsToricSum`, `IsTwistedSum`, `wtM`, `C0`, `cmConst`, `cWt`, `latDisc`, `jLat`, `IsIntLattice`, `beta`, `coordIn`, `IsEisValue`, `IsDefSum`, `iterD`. | none |
| P13.S5.R05.D4 | `GlobalTheory.CMVal.IntAt` | DEVIATION | Two issues: (1) `(a)` introduced `${\mathsf r}\in\R$` (and wrote `\le {\mathsf r}` twice) while writing plain C.1 fixed letter `$r$` (`r = k+m-1`) in *"denominator exponent at most $r$"* and *"at most $\ell^r$"* (fault `(d)`); (2) `(c)` defined `e_\ell(\mathfrak f)` and `c_\ell(\mathfrak f)` for any ideal `\mathfrak f` and `\ell`, masking Lean's totality values `multiplicity v.asIdeal ⊥ = 0` and `padicValInt l _ = 0` for non-prime `l` (fault `(a)`). | Replaced `$r$` by `${\mathsf r}$` twice in `(a)`; restricted `(c)` to *"a non-zero ideal $\mathfrak f$ of $\cO_{\Ep}$ and a prime $\ell$"*. |
| P13.S5.R05.D5 | `GlobalTheory.LatVal.TorsTransport` | EXACT | Matches `TorsTransport` (`\varpi_0,\varpi_1 \ne 0` explicit), `IsInvIdealOf`, `IsLatOf`, `Fixes`, `IsGlobalArtin`, `Gab`, `toAb`, `IsSymbol`, `upIdele`, `classOf`. | none |
| P13.S5.R05.L1 | `GlobalTheory.T.powerIntegralValuationLowerBound_iff_forall_embedding` | EXACT (stronger) | `(b)` includes additional elementary `Sz` lemmas (`sz_neg`, `-1` for `l`, `+1` for `l^{-1}`, `-v_l(N)` for `N != 0`, `h` for `1/h!`), all proved in text; `(a),(c),(d)` match exact roots. | none |
| P13.S5.R05.L2 | `GlobalTheory.CMVal.PicFin.finite_picO` | EXACT (stronger) | `(a)`–`(e)` match Lean roots; `(f)` states algebraicity of `\chi_s(y)`, rationality of `\|y\|^s`, and `|\sigma(\chi_f(y))| = 1`, all proved in full in text (extracted from `LatEnt`/`TransportProof`). | none |
| P13.S5.R05.L3 | `GlobalTheory.HomothetyLatSum.homothety` | EXACT | `homothety`, `exists_isLatSum_of_mk_eq`, `classInv_of_unit_trivial`, `DefiningCoordinates.{Homothety, ClassInvariance}`. Stated for `s >= 1` because `D3(b)` defines class terms / toric / twisted sums for `s >= 1` and `DefiningCoordinates.Statement` uses `1 <= s` (the Lean lemmas `(a)–(c)` hold also for `s = 0`). | none |
| P13.S5.R05.L4 | `GlobalTheory.CMVal.LatEnt.exists_isLatSum` | EXACT (stronger) | Discharges the outer hypothesis `HeckeOne.entire_of_not_normPow` via `A.4.6` (recorded in `rem:P13.S5.R05.L4.ledger`). | none |
| P13.S5.R05.L5 | `GlobalTheory.ZetaDenom.zetaDenominators` | EXACT (stronger) | Lean's first root states `F = E+` under `SiegelKlingenDeligneRibet`; printed lemma states it for every totally real field `F` (from `A.4.7`) and additionally `D_l(z) = 0` for `l >= n+2`, both proved in full in text. | none |
| P13.S5.R05.L6 | `GlobalTheory.T.heckeWeightTwoContinuation_of_functionalEquation` | EXACT (stronger) | Discharges Lean premise `PartialZetaFunctionalEquation` via `A.4.7` (noted in `rem:P13.S5.R05.L6.ledger`); `(H1)`–`(H5)` match `HeckeWeightTwo`, `IsContinuation`, `HasExpansion`, `cK F 2 = |d_F|^{1/2}`, `omegaFactor = |d_F|^{1/2} N a`. | none |
| P13.S5.R05.L7 | `GlobalTheory.T.cmLattice_derivClassInvariance_of_hecke` | EXACT | States `DerivFormula` from `DefiningCoordinates.Statement` (first conjuncts `Homothety`, `ClassInvariance` are already `L3`; dual-form clauses unused and declared in `rem:P13.S5.R05.L7.ledger`); discharges `HeckeWeightTwo` via `L6`. | none |
| P13.S5.R05.L8 | `GlobalTheory.T.cmLatticeDividedPowerJetIntegrality_of_ellipticCM` | EXACT | Discharges four published theorems via preamble; `(J1)`–`(J2)` match `LatJet.JetInt` and `AllLat` field for field. | none |
| P13.S5.R05.L9 | `GlobalTheory.JetExp.expansion_of_jetInt` | EXACT | Matches `LatVal.Expansion` (`c_l(f) != 0` unused, noted in proof). | none |
| P13.S5.R05.L10 | `GlobalTheory.T.latticeValueIntegrality_unramified_of_jetIntegrality` | EXACT | Combines `LatIntUnr` (`c_vp = 0`) and `LatIntRam` (`c_vp != 0`). | none |
| P13.S5.R05.L11 | `GlobalTheory.T.latticeValueIsAlgebraic_of_ellipticCM_theorems` | EXACT | Discharges four published theorems; matches `LatAlg` and `IsLatDatum`. | none |
| P13.S5.R05.L12 | `GlobalTheory.T.latticeValueConjugation_of_ellipticCM_theorems` | EXACT | Discharges four published theorems; matches `LatConj`, `IsConjWt`. | none |
| P13.S5.R05.L13 | `GlobalTheory.LatVal.CurveTransport.exists_curve_torsTransport` | EXACT | `(a)` matches `exists_curve_torsTransport` + `exists_transports`; `(b)` matches `PeriodEx`; `(c)` matches `disc_j_of_torsTransport`. | none |
| P13.S5.R05.L14 | `GlobalTheory.HeckeEps.locEps` | EXACT | Defines `locEps`, `finEps`, `gaussSumAt`; `(E1)`–`(E4)` match `locEps_mul_of_unrAt`, `expAt_mul_of_unrAt`, `locEps_tame_twist`, `locEps_mul_tame`, `isAwayUnit_of_locK`. | none |
| P13.S5.R05 | `GlobalTheory.JoinFun.joinOut_of_five` | EXACT | Matches `JoinOut` = `ToricDenominator ∧ Transport ∧ TwistedTransport ∧ ZetaDenominators ∧ SqTop.Refl` and all five published premises. | none |
| P13.S5.R06 | `GlobalTheory.Mem.LiteralAutomorphy.evaluation_grid_of_join` | DEVIATION | Content exact: 10 hypotheses, `(a)` = `ExGrid`, `(b)` = `EvLgG (GridA CF)`, `Full`, `SqIn`, `BottomsWith`, `EvG`, `large₂`, `Fr.at` agree with Lean. However, `(toric)` reused the C.1 fixed letter `$x$` (scale `x >= x_0` in `(a)`) for the first toric sum and `$y$` (`y/x \in \sigma_0(\LL)`) (fault `(d)`). | Renamed toric sums `$x, y$` (`y/x`) to `$\mathcal L_1,\mathcal L_2$` (`\mathcal L_2/\mathcal L_1`) in `(toric)`. |
| P13.S5.R13.L1 | `Formalism.AtG.gridHeightBoundIndexed` | DEVIATION | Printed `(ii)` added `and $B\ge0$`, dropping the `m = 0, B < 0` case allowed by `GridHeightBoundIndexed` (`∀ ij : Fin 0 × Fin 0` is vacuous; `grid_squares_index_estimate` proves `0 <= B` from `(ii)` when `m >= 1`). (`z_A, z'_A, z_T, z^0_T, z^1_T \in \mathbb K^\times` vs `K` intentionally avoids Lean's `vw w 0 = 0` totality convention; `W_0` and `1 <= s <= hd` weaken `(i),(iii)` to what the proof uses.) | Removed `; and $B\ge0$` from `(ii)` and added the two-sentence `m=0` / `m>=1` deduction of `B>=0` at the start of the proof. No proof repair needed. |
| P13.S5.R13.L2 | `Formalism.AtG.norm_height_bound` | EXACT | Matches `DisjointUnionFactorProduct` (`x != 0`, `dl >= 0`, `-(3*dl) <= vw`, `HtLe`). | none |
| P13.S5.R13.L3 | `Formalism.L2.Indef.Tree.size_le` | EXACT | Matches `size_le` and `FunData`; explicitly flags `b > 0` implied by `(H1),(B5)` (`b >= 32`) and documents `log 0 = 0`, `y/0 = 0` in `\mathsf P, e_{\varsigma_*}`. | none |
| P13.S5.R13 | `Formalism.L2.Indef.Tree.functional_lower_bound_of_conditions_numeric` | EXACT (stronger) | Assumes `(THB)` height bounds only for `1 <= s <= hd(\square)` rather than all `s : \Z` (explicitly noted after theorem; proof uses only `1 <= s <= hd(\square)`). All remaining hypotheses and `FUN` match. | none |

## 2. Lean evidence for every DEVIATION and WRONG

### P13.S4.R43.L8 (DEVIATION, fault (b)/omitted conjunct; corrected; needs proof repair)

Lean (`Development/AbelianVarietyTheory/Proofs/UnramifiedDepth/PadicIntAlgebraOfIsAdicCompleteMatrixUnique.lean:38-50`):
```lean
theorem padicInt_algebra_of_isAdicComplete_and_matrix_unique :
    ∀ (p : ℕ) [Fact p.Prime] (O : Type) [CommRing O] [IsAdicComplete (Ideal.span {(p : O)}) O],
      Nonempty (Algebra ℤ_[p] O) ∧ ∀ [Algebra ℤ_[p] O] (n : ℕ)
        (f : ℤ_[p] →+* Matrix (Fin n) (Fin n) O) (c : ℤ_[p]),
        f c = algebraMap ℤ_[p] O c • (1 : Matrix (Fin n) (Fin n) O) := by
  intro p _ O _ _
  refine ⟨?_, fun n f c => ?_⟩
  · obtain ⟨φ⟩ := nonempty_padicInt_ringHom p O _ (Ideal.mem_span_singleton_self _)
    exact ⟨φ.toAlgebra⟩
  · rw [padicInt_ringHom_matrix_ext p O n f
      ((algebraMap O (Matrix (Fin n) (Fin n) O)).comp (algebraMap ℤ_[p] O)) c,
      RingHom.comp_apply, Algebra.algebraMap_eq_smul_one (A := Matrix (Fin n) (Fin n) O)]
```

Differences:
1. The hypothesis `p` prime (`[Fact p.Prime]`) was implicit/missing in `L8`.
2. Only the first conjunct `Nonempty (Algebra ℤ_[p] O)` was stated; the second conjunct (that for every $\Z_p$-algebra structure on $\mathsf O$, every $\mathsf n\ge0$, and every ring homomorphism $\mathsf f:\Z_p\to M_{\mathsf n}(\mathsf O)$, $\mathsf f$ is scalar multiplication by $\beta$) was completely omitted.

Change (`paper/tex/sections/P13_S4_j.tex`):
- Added *"Let $p$ be a prime."* and split the conclusion into `(a)` (existence of $\Z_p\to\mathsf O$) and `(b)` (uniqueness/scalarity of $\mathsf f:\Z_p\to M_{\mathsf n}(\mathsf O)$ relative to any $\Z_p$-algebra structure $\beta:\Z_p\to\mathsf O$).
- Added Ledger remark `rem:P13.S4.R43.L8.ledger` after the proof stating that `(a)` is proved in the text while `(b)` is established in Lean via `GlobalTheory.ChF.padicInt_algebra_of_isAdicComplete_and_matrix_unique` (private helper `padicInt_ringHom_matrix_ext`) from density of $\Z$ in $\Z_p$ and $p$-adic separatedness of $\mathsf O$.
- Updated `rem:P13.S4.R43.ledger` so it claims a complete proof only for `L8(a)` and cross-references `rem:P13.S4.R43.L8.ledger` for `(b)`.

### P13.S5.R05.D4 (DEVIATION, faults (d) and (a); corrected)

Lean (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/VpBounds.lean:26-48` and `Development/AbelianVarietyTheory/Definitions/Divisors/IsFinSetSplitPlacesCoprimeConductor.lean:22-23`):
```lean
def expIn (𝔣 : Ideal (OF E)) (v : HeightOneSpectrum (OF E)) : ℕ := multiplicity v.asIdeal 𝔣
...
def a0 (𝔣 : Ideal (OF E)) (l : ℕ) : ℕ :=
  sSup {n | ∃ v : HeightOneSpectrum (OF E), (l : OF E) ∈ v.asIdeal ∧ expIn 𝔣 v = n}
def c_vp (𝔣 : Ideal (OF E)) (l : ℕ) : ℝ :=
  if ∃ v : HeightOneSpectrum (OF E), (l : OF E) ∈ v.asIdeal ∧ v.asIdeal ∣ 𝔣 then (a0 𝔣 l : ℝ) else delta_vp E l
def delta_vp (E : Type) [Field E] [NumberField E] (l : ℕ) : ℝ :=
  (padicValInt l (discr E) : ℝ) / (Module.finrank ℚ E : ℝ)
```
And `ValGe_vp` (`VpBounds.lean:15`) / `Sz` (`TorsTransport.lean:17`) quantify over a real parameter `r : ℝ`.

Differences:
1. In `D4(a)` (`P13_S5_a.tex:56`), after declaring `{\mathsf r}\in\R` and using `\le {\mathsf r}` and `\mathrm{Sz}_\lambda({\mathsf r},{\mathsf a})`, the prose wrote *"denominator exponent at most $r$ at $\ell$"* and *"$\lambda$-size at most $\ell^r$"* using plain italic `$r$`, which is a fixed letter of C.1 ($r = k + m - 1$).
2. In `D4(c)` (`P13_S5_a.tex:58`), *"For a CM field $E$, an ideal $\mathfrak f$ of $\cO_{\Ep}$ and $\ell$"* omitted non-zero (`\mathfrak f \ne 0`, where Lean `multiplicity v ⊥ = 0` by totality) and primality of `\ell` (`padicValInt l _ = 0` for non-prime `l`, whereas the sentence immediately after uses `v_\ell(d_E)` and later results apply `(c)` only to base conductors `\mathfrak f \ne 0` and primes `\ell`).

Change (`paper/tex/sections/P13_S5_a.tex`):
- Line 56: `$r$` -> `${\mathsf r}$` twice (`at most ${\mathsf r}$ at $\ell$` and `at most $\ell^{\mathsf r}$`).
- Line 58: `an ideal $\mathfrak f$ of $\cO_{\Ep}$ and $\ell$` -> `a non-zero ideal $\mathfrak f$ of $\cO_{\Ep}$ and a prime $\ell$`.
- No proof repair needed (`D4` is a definition; all downstream uses take `\mathfrak f` a base conductor, hence non-zero, and `\ell` prime).

### P13.S5.R06 (DEVIATION, fault (d); corrected)

Lean (`Development/AbelianVarietyTheory/Definitions/Divisors/SlopeTestRemainingChoicesAlt.lean:24-30`):
```lean
structure SqIn (σ : K →+* ℂ) : Prop where
  norms : BottomsWith G μ₀ (fun _ => True) → BottomsWith G μ₀ fun z => z ∈ Set.range σ
  toric : ∀ (i j : Fin D.R.m) (s : ℕ) (c : Bool) (x y : ℂ), 1 ≤ s → s ≤ halfRank D i j → IsTor G i j s (nuH G μ₀ i j) x →
    IsTor G i j s (nuH G μ₀ i j * delOf Lc c) y → y / x ∈ Set.range σ
```

Difference:
Line 8 of `P13_S5_b.tex` translated the Lean dummy variable `x` in `SqIn.toric` literally into *"all $x,y\in\C$ with $x\ne0$ such that $x$ is a toric sum ... and $y$ one for ... $y/x\in\sigma_0(\LL)$"*, reusing the C.1 fixed letter `$x$` (which denotes the scale in part `(a)` two lines below: *"at $x\ge x_0$, $b=e^{x^\eps}$"*).

Change (`paper/tex/sections/P13_S5_b.tex:8`):
- Renamed `$x,y\in\C$`, `$x\ne0$`, `$x$`, `$y$`, `$y/x$` in `(toric)` to `$\mathcal L_1,\mathcal L_2\in\C$`, `$\mathcal L_1\ne0$`, `$\mathcal L_1$`, `$\mathcal L_2$`, `$\mathcal L_2/\mathcal L_1$` (matching `P13_S5_a.tex:459`). Note `$x\ne0$` (`\mathcal L_1\ne0`) is retained per C.1 item 6 to avoid Lean's `y / 0 = 0 ∈ Set.range σ`. The proof of `R06` does not unfold `(toric)`, so no proof changes are needed.

### P13.S5.R13.L1 (DEVIATION, dropped edge case `m = 0, B < 0`; corrected)

Lean (`Formalism/LocalToGlobal/ExponentGrids/ExplicitSizeInequalityIndexed.lean:50-77` and `ExponentGridsProofs/GridSquaresIndexEstimate.lean:40-55`):
```lean
    (∀ ij, HtLe (fun _ => 0) (zA ij) B ∧ HtLe (fun _ => 0) (zA' ij) B) →
    (∀ ij s, HtLe (gT ij s) (zT ij s) B) → (∀ ij b s, HtLe (gT ij s) (zTd ij b s) B) →
```
`GridHeightBoundIndexed` does **not** assume `0 ≤ B`. When `m = 0`, `G_0` is empty and the `∀ ij` bounds hold vacuously for any `B : ℝ` (including `B < 0`), while `grid_squares_index_estimate` handles `m = 0` by `subst hm; simp` (`0 ≤ 0`) and for `m ≠ 0` deduces `have hB0 : 0 ≤ B := by ... simpa using hA ij ∅`.

Difference:
Line 74 of `P13_S5_b.tex` appended `; and $B\ge0$` to `(ii)`, unnecessarily dropping the `m = 0, B < 0` case of Lean's statement.

Change (`paper/tex/sections/P13_S5_b.tex:74,86`):
- Removed `; and $B\ge0$` from `(ii)` on line 74.
- Added *"If $m=0$, both sides equal $0$ ($G_0=\varnothing$). Assume henceforth $m\ge1$; taking any $\square\in G_m$ in (ii) gives $B\ge0$ (as $\ell_w\ge0$)."* at the start of the derivation in the proof (line 86), keeping the printed proof complete with no proof repair needed.

## 3. Observations on checked EXACT / EXACT (stronger) results

- **Stronger printed statements (`7` results, all justified):**
  1. `P13.S4.R43.L9`: Discharges the three Lean hypotheses on `nEval` directly from the definition in `L5` at the end of the proof.
  2. `P13.S5.R05.L1(b)`: Adds five elementary `Sz` facts (proven in text from multiplicativity of `|·|_l`, `|N|_l = l^{-v_l(N)}`, `v_l(h!) <= h`).
  3. `P13.S5.R05.L2(f)`: Extracts and proves algebraicity of `\chi_s(y)`, rationality of `\|y\|^s`, and `|\sigma(\chi_f(y))| = 1` for arbitrary `\sigma \in \mathrm{Aut}(\C)`.
  4. `P13.S5.R05.L4`: Discharges `GlobalTheory.HeckeOne.entire_of_not_normPow` via `A.4.6` (documented in `rem:P13.S5.R05.L4.ledger`).
  5. `P13.S5.R05.L5`: Proved in text for all totally real `F` (from `A.4.7`) and explicitly states `D_\ell(z) = 0` for primes `\ell >= n + 2`; Lean's first root `zetaDenominators` is stated for `F = E+` under `SiegelKlingenDeligneRibet` (`ZetaDenominatorsReal.cm` is inside its file).
  6. `P13.S5.R05.L6`: Discharges `PartialZetaFunctionalEquation` via `A.4.7` (documented in `rem:P13.S5.R05.L6.ledger`).
  7. `P13.S5.R13`: Assumes `(THB)` height bounds only for `1 <= s <= \mathrm{hd}(\square)` rather than all `s : \Z`; explicitly noted after the theorem (only `1 <= s <= \mathrm{hd}(\square)` is used in Step 5).
- **Totality & domain conventions verified (not changed):**
  - `P13.S4.R43.L5`: Explicitly documents `nEval = 0` outside nilpotent tuples (`a` not nilpotent never occurs).
  - `P13.S5.R05.L3`: Stated for `s >= 1` because `D3(b)` defines class terms / toric / twisted sums for `s >= 1` and `DefiningCoordinates.Statement` uses `1 <= s` (Lean `HomothetyLatSum.homothety` and `exists_isLatSum_of_mk_eq` also hold at `s = 0`).
  - `P13.S5.R13.L1`: Restricts `z_A(\square), z'_A(\square), z_T(\square,s), z^0_T(\square,s), z^1_T(\square,s)` to `\mathbb K^\times` rather than `\mathbb K` because in Section 1 of Part XIII `v_w(0) = +\infty` (`0` is excluded), whereas Lean sets `vw w 0 = 0`; in the user `P13.S5.R13`, `(INT)` and `(THB)` explicitly enforce `≠ 0`.
  - `P13.S5.R13.L3`: Explicitly flags `b > 0` implied by `(H1)` and `(B5)` (`b >= 32`) and documents Lean's `log 0 = 0`, `y/0 = 0` conventions in `\mathsf P, e_{\varsigma_*}`.
