# Statement audit, batch P11_a

Files audited:
- `E:/Riemann Hypothesis/paper/tex/sections/P11_S1.tex` (10 numbered results)
- `E:/Riemann Hypothesis/paper/tex/sections/P11_S2_a.tex` (3 numbered results)
- `E:/Riemann Hypothesis/paper/tex/sections/P11_S2_b.tex` (16 numbered results)

Total: **29** numbered results (`\label{res:...}` excluding `.rem` / `.ledger` / `.Ledger*` remarks: 9 remarks in `P11_S1.tex`, 4 in `P11_S2_a.tex`, 5 in `P11_S2_b.tex`).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), checked directly in Lean source files and via `rhq.py` / `rhx.py`.

Totals:
- **EXACT**: `21` (`8` in `P11_S1.tex`, `3` in `P11_S2_a.tex`, `10` in `P11_S2_b.tex`)
- **DEVIATION**: `6` (`P11.S1.R06`, `P11.S1.R08`, `P11.S2.R07.D3`, `P11.S2.R07.L6`, `P11.S2.R07.L9`, `P11.S2.R07.L11`)
- **WRONG**: `2` (`P11.S2.R07.L10`, `P11.S2.R07.L12`)
- **Statements corrected**: `8` (all 6 `DEVIATION` + 2 `WRONG` results are repaired by minimal edits to `R06`, `R08` in `P11_S1.tex` and `D3`, `L6`, `L9`, `L10` in `P11_S2_b.tex` — fixing `(W5),(W6),(W10)` in `L10` also resolves the inherited defects in `L11` and `L12` — plus a one-reference preamble totality update in `P11_S2_b.tex` for `L4`).
- **Proofs needing repair (`needs_proof_repair`)**: none (all printed proofs remain valid, or delegate non-reconstructed steps to existing `Ledger` remarks).

Edited files and recompilation (`build_section.py ... --name <key>_audit`):
- `P11_S1_audit` (`P11_S1.tex`): `OK`, `18` pages, `0` undefined control sequences, `0` multiply defined labels, `14` expected cross-file undefined references, `1` pre-existing overfull box > 10pt (33pt at lines 302–303).
- `P11_S2_b_audit` (`P11_S2_b.tex`): `OK`, `22` pages, `0` undefined control sequences, `0` multiply defined labels, `15` expected cross-file undefined references, `7` pre-existing overfull boxes > 10pt (max 43pt at lines 230–231; 0 on edited lines).
- `P11_S2_a.tex`: unedited (`3` `EXACT` results).

Originals before edits backed up in `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P11_a/*.orig`.

---

## 1. Summary Table

### `P11_S1.tex` (10 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S1.R01 | `Formalism.BasicNotions.NData` | EXACT | `(H1)–(H14)` match `NData`, `TameGenAt`, `Places`/`LData`/`shaLen`, and `ReciprocityTheory.Gal.Ine` (trivial residue action on `A_v`) | none |
| P11.S1.R02 | `Formalism.BasicNotions.NData.etaLoc` | EXACT | `(a)–(f)` match `etaLoc`, `MtUp`, `MtLow`, `vcc`, `mult`, `ccIdeal`, `ccAt`, `lenUnit`, `etaSum`, `Rows.Data.Zj`; totality notes explicitly handle `z ∉ Z_i` and `j ∉ [1, m]` | none |
| P11.S1.R03 | `GlobalTheory.EtaJoin.ratSub` | EXACT | matches `ratSub`, `lat`, `up`, `low`, `etaRat`, `ZRat`, `Idx.Z0`, `Col.lenUW` | none |
| P11.S1.R04 | `GlobalTheory.T.lattice_inf_subspace_baseChange_dvr` | EXACT | matches all 6 Lean roots (`lattice_inf_subspace_baseChange_dvr`, `latticeProjection_baseChange_dvr_comm`, `normalizedLength_latticeQuotient_baseChange_eq`, `span_image_semilinear_lattice_eq`, `fg_inf_sup_of_isCompl'`, `coeffEmbedding_integers_resChar_unit`) | none |
| P11.S1.R05 | `GlobalTheory.T.congruenceLength_finset_sup_eq_sum` | EXACT | matches `congruenceLength_finset_sup_eq_sum`, `disjoint_finset_sup_of_supIndep_sup'`, and `finiteLength_lattice_projection_quotient` | none |
| P11.S1.R07 | `GlobalTheory.EtaJoinSum.sum_etaLoc_eq_etaRat` | EXACT | stronger in `(b)`: abstracts `HeckeStdTw + LatStable` into `(D1)–(D3)` (`sum_etaLoc_eq_etaRat` uses `SpecPr`, `(D1)–(D3)` come from `R06(iii),(v)` as noted in `R07.rem`); `(a)` matches `etaJ_eq_zero_of_untwisted` | none |
| P11.S1.R06 | `GlobalTheory.T.etaJ_local_compatibility_alt` | DEVIATION | fault (c): first Lean root `etaJ_local_compatibility_alt` is the downstream Part XIV assembly entered in `R07.ledger`(3), whereas the printed proposition proves the algebraic decomposition (`rationalForm_eq_sum_localisation_projections`, `integralFormLattice_eq_sum_localised_lattices`, `generalizedEigenPartProjector_mem_heckeAlgebra`, `NormalizedLocalCompatibility`); also Lean's `(ii)` has an unused `L.FG` stable-lattice hypothesis and `NormalizedLocalCompatibility.iotaC_coh` fixes the complex embedding of `\cO_i` from the point | appended clarifying sentence inside `res:P11.S1.R06` referencing `res:P11.S1.R06.rem` and `res:P11.S1.R07.ledger`(3) |
| P11.S1.R08 | `Formalism.BasicNotions.Idx.TjL` | DEVIATION | printed setup had `y \in L^H_j \iff \iota_j(y) \in \mathsf M^{\rm int}_j` (the `\mathsf O`-lattice), whereas `DivX.jM_lat` requires `\iota_j(y)` to lie in the `\sigma_0(\OL)`-span of the finite spanning set `(D.what₂.MjLat j).gen` of `\mathsf M_j` | named the spanning set `\Gamma_j \subset \mathsf M_j` and replaced `\iota_j(y) \in \mathsf M^{\rm int}_j` with `\iota_j(y)` lying in the `\sigma_0(\OL)`-span of `\Gamma_j` |
| P11.S1.R09 | `Formalism.MainNotions.TruncatedSeriesCountingIdentities.Br.hecke_length_bound` | EXACT | stronger/matching under `\ell \in \mathfrak m_{\mathcal O}` (proves `\mathcal C` has finite length; matches `EndomorphismIndexBound` and `hecke_length_bound`) | none |
| P11.S1.R12 | `GlobalTheory.T.goodPointMultiplicityLeRank_proof` | EXACT | stronger abstraction for arbitrary `G(i)` matching `multLe_of_rank` (`R12.rem` records the Lean specialisation); handles `Z^{\rm good}_i = \emptyset` cleanly in the proof | none |

### `P11_S2_a.tex` (3 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S2.R01 | `GlobalTheory.NL.wach_used_clauses` | EXACT | `(A)` matches `fontaine_bounds` + `fontaineProperties_all_places`, `(B)` matches `exists_wachFunctor_comparison_of_bhattScholze`, `(C)` `(C1)–(C17)` match `DeltaInvariantNormBound` (`wach_used_clauses`) | none |
| P11.S2.R01a | `GlobalTheory.HWL.exists_hw_fon_cmp_ties` | EXACT | matches `exists_hw_fon_cmp_ties` and period/Fontaine/comparison/`\theta`-tie definitions (`LocPrime`, `LocAinf`, `LocTied`, `EtSit`, `CmpSit`, `Ties`) | none |
| P11.S2.R01b | `GlobalTheory.T.localConstants_from_admitted_local_Galois_statements` | EXACT | matches `LiftingTheory.aux₃ D HW F 10 23 32 32` (`(L1)–(L8)`, `coreDesc`, `LiftGaloisDescent`) and carries the same three unused local Galois assumptions as the Lean theorem | none |

### `P11_S2_b.tex` (16 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S2.R07.D1 | `Formalism.WeaklyAdmissibleFiltrations.PeriodData` | EXACT | matches `PeriodData`, `LocLat`, `LatHom`, `IsCrys`, `FildR`, `LatHom.LiftF`, `LatHom.col`, `ColLeR` | none |
| P11.S2.R07.D2 | `Formalism.WeaklyAdmissibleFiltrations.Letters` | EXACT | matches `Letters`, `LT`, `LT.win`, `CutsOK`, `ThickLe2`, `SizesOK`, `WordOK`, `sigPar`, `rF`, `rrPar`, `kapPar`, `ePar`, `ThmELiftAt`; `D2.rem` explains `GoodCoeffs` automatic from lettering | none |
| P11.S2.R07.L1 | `Formalism.MainNotions.WachCoordinates.ThmEBound` | EXACT | matches `ThmEBound 800` (`thmEBound_holds`), `rF_le`, `vPP1_le` (`\mathfrak g \le h` forces `h \ge 1`) | none |
| P11.S2.R07.L2 | `Formalism.ExponentWindows.CutPlace` | EXACT | `(i)–(v)` match all 9 clauses of `CutPlace` (`exists_cuts_of_sparse_thick`) | none |
| P11.S2.R07.L3 | `Formalism.MainNotions.WachCoordinates.AprimeConfig` | EXACT | matches `AprimeConfig (10^5)` via `aprimeConfig_holds` → `exists_cuts_exponent_bounds` → `exists_constant_exponent_inequalities` (`C = 100000`) | none |
| P11.S2.R07.L4 | `Formalism.MainNotions.WachCoordinates.corAAt_of` | EXACT | matches `corAAt_of` (`CorAAt` with `C = max(10^5, 4C_1)`), `H1fGeneratorBound` (`(n+1)r`), and `Real.logb p 0 = 0` | preamble totality sentence updated to cite `\cref{res:P11.S2.R07.L4}` alongside `\cref{res:P11.S2.R07}` |
| P11.S2.R07.L5 | `Formalism.MainNotions.N.Ln03.lift_of_caseA_rich` | EXACT | matches `lift_of_caseA_rich`, `BCAt`, `admBC`, `thmELiftAt_bc`, `thmELiftAt_rot`, `exists_rot` (`N(n) = n`) | none |
| P11.S2.R07.D3 | `Formalism.ExponentWindows.E.Base` | DEVIATION | `(d)` wrote `Fix also integers j, M, \mathfrak g, \sigma`, omitting `\in \N`, whereas Lean uses `ℕ` and negative values make `\Xi`, `P^j_c`, `p^\sigma` undefined | changed `j, M, \mathfrak g, \sigma` in `(d)` to `j, M, \mathfrak g, \sigma \in \N` |
| P11.S2.R07.L6 | `Formalism.ExponentWindows.E.RhoExists` | DEVIATION | lemma header restricts `(b)` to `(j,M,\mathfrak g)`-good bases and `c \in \mathrm{Cu}`, whereas `E.RhoFun` holds for any base and any `c \in \Z/n` | added parenthetical note at the end of `(b)` stating this generality |
| P11.S2.R07.L7 | `Formalism.ExponentWindows.E.Step1` | EXACT | matches `E.Step1` | none |
| P11.S2.R07.L8 | `Formalism.ExponentWindows.E.ThmEAssembly` | EXACT | matches `E.ThmEAssembly` | none |
| P11.S2.R07.L9 | `Formalism.ExponentWindows.E.ArcLiftOfLocalizationData` | DEVIATION | omitted `k_0 \in \N` in `(Y14)` and `0 \le k` in conclusion (`PPval` and `ArcLiftOfLocalizationData` use `k₀, k : ℕ`) | added `k_0 \in \N` in `(Y14)` and `0 \le k \le 2\kappa` in the conclusion |
| P11.S2.R07.L10 | `Formalism.BasicNotions.LocWach` | WRONG | (1) `(W5)` dropped `h < (p-1)M`, jump bounds in `[-h, h]`, and `HerrCocycleAtLetter` (`(\gamma-1)y, z \in \pi_0^M N^\Delta`); (2) `(W6)` dropped `h < (p-1)M`, crystalline/jump bounds, and `HerrCocycleAtLetter` (both false on `(0, e)` for `T = \mathbf 1`); (3) `(W10)` asserted `(Y1)–(Y14)` under `(E1)–(E4)` alone (ill-defined `e_{\mathrm{in}}, \kappa, \varrho` without `(E5)`, and `(Y13)` false without `(E6)`) | restored full `F1`/`HerrCocycleAtLetter` conditions in `(W5)`, full `F2`/`HerrCocycleAtLetter` conditions in `(W6)`, and `(E1)–(E6)` with `\varrho, e_{\mathrm{in}}, \kappa` of `D2(f)` in `(W10)` |
| P11.S2.R07.L11 | `Formalism.MainNotions.WachCoordinates.Br.crystalline_lifting_second_form` | DEVIATION | cross-referenced hypotheses of `L10`, inheriting `(W5),(W6),(W10)` defects prior to `L10`'s repair (also omits unused `p2a` part of `BrHyp2.herr`) | resolved by fixing `(W5),(W6),(W10)` in `L10` |
| P11.S2.R07.L12 | `GlobalTheory.T.localLifting_theoremE_hypotheses_admitted` | WRONG | concluded `(W1)–(W10)` of `L10` hold, which prior to repair asserted the false `(W5),(W6)` and ill-defined `(W10)` (first Lean root produces `WachCoordinates.admitted`, yielding `(W1)–(W10)` via `LocalTheoremOfInputs`) | resolved by fixing `(W5),(W6),(W10)` in `L10` |
| P11.S2.R07 | `GlobalTheory.T.theoremE_corollaryA_closing_all_data` | EXACT | matches `ThmECorA.closing` (`Conclusion1 D 800` and `∀ C₂ ≥ C₀, Conclusion2 D C₂`; Remark (2) explains vacuity for ramified `K`) | none |

---

## 2. Lean Evidence for DEVIATION and WRONG Results

### `P11.S1.R06` (`P11_S1.tex`, DEVIATION — fault (c) & weaker hypotheses)

First Lean root `GlobalTheory.T.etaJ_local_compatibility_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EtaJLocalCompatibility.lean:50-51`):
```lean
theorem _root_.GlobalTheory.T.etaJ_local_compatibility_alt : ∀ ...
    ∀ (x : St P) (l : _root_.GlobalTheory.HeightCounting.Up.StrictHenselianAcyclicLevel hL x)
      (big : (Dof x).what₂.places.Pl → Finset ℂ) (L : LocAll (lay0 (Dof x))),
    ... (M : MtFam (withLoc L)) (Tn : NormalizedLocalCompatibility (withLoc L) M) ... →
    ∀ (j : ℕ) (v : B.places.Pl), 1 ≤ j → j ≤ (Dof x).R.m →
      ∀ v' : (withLoc L).what₂.places.Pl, HEq v' v → (withLoc L).what₂.etaJ j v' = P.q.eta j v
```
This first root is the Part XIV member-construction assembly listed in `res:P11.S1.R07.ledger` (3). The algebraic decomposition printed in `P11.S1.R06` corresponds to the secondary roots `rationalForm_eq_sum_localisation_projections`, `integralFormLattice_eq_sum_localised_lattices`, `generalizedEigenPartProjector_mem_heckeAlgebra` (which carries an unused finitely generated `S`-stable lattice hypothesis `L : Submodule O V`), and `NormalizedLocalCompatibility` (`Formalism/LocalToGlobal/NormalizedHeckeFactors/HeckeStdTwOfStd.lean:133-135`), where `iotaC_coh : ∀ j w i (h : i ∈ D.nd.locs j w) (z : D.nd.O i), iotaOC D i z = iotaC j w (phO j w i h z)` uses the fixed complex embedding `iotaOC D i` of `\cO_i` from the point:
```lean
theorem _root_.GlobalTheory.T.generalizedEigenPartProjector_mem_heckeAlgebra :
    ∀ (O K V : Type) ... (L : Submodule O V), L.FG → Submodule.span K (L : Set V) = ⊤ →
    (∀ a ∈ S, ∀ x ∈ L, a x ∈ L) → ∀ 𝔪 : Ideal (Algebra.adjoin O S),
      ∃ t ∈ Algebra.adjoin O S, (∀ x ∈ NCov.part (Algebra.adjoin O S) 𝔪, t x = x) ∧
        ∀ x ∈ NCov.off (Algebra.adjoin O S) 𝔪, t x = 0
```
Correction (`P11_S1.tex:247`): appended a parenthetical clarifying sentence pointing to `res:P11.S1.R06.rem` and `res:P11.S1.R07.ledger`(3). Proof needs no repair.

---

### `P11.S1.R08` (`P11_S1.tex`, DEVIATION — `\OL`-span vs `\mathsf O`-lattice for `L^H_j`)

In `Formalism.BasicNotions.DivX` (`Formalism/LocalRingCardinality/DataDIV.lean:476-483`):
```lean
  jM : ∀ j, (MjH j).V →ₛₗ[D.what₂.embLL] D.what₂.Mj j
  jM_basis : ∀ j, LinearIndependent ℂ (fun i => jM j ((MjH j).b i)) ∧
    Submodule.span ℂ (Set.range (fun i => jM j ((MjH j).b i))) = ⊤

  jM_lat : ∀ j, 1 ≤ j → j ≤ D.R.m → ∀ x, x ∈ (MjH j).L ↔ ∃ c : D.what₂.Mj j → 𝓞 D.what₂.LL,
    jM j x = ∑ v ∈ (D.what₂.MjLat j).gen, D.what₂.embLL ((c v : 𝓞 D.what₂.LL) : D.what₂.LL) • v
```
By contrast with `Rows.OLat.carrier` (`c : V → D.O`, used for `\mathsf M_j^{\rm int}` and `MtLat` in `(a)` `TjL`), `jM_lat` defines `L^H_j` via `c : M_j → 𝓞 \LL` mapped through `\sigma_0 = embLL`, i.e., the `\sigma_0(\OL)`-span of the spanning set `(D.what₂.MjLat j).gen`.

Correction (`P11_S1.tex:276`): introduced `\Gamma_j \subset \mathsf M_j` for the finite spanning set of `\mathsf M_j` and replaced `\iota_j(y) \in \mathsf M^{\rm int}_j` with `\iota_j(y)` lying in the `\sigma_0(\OL)`-span of `\Gamma_j`. (Definition; no proof.)

---

### `P11.S2.R07.D3` (`P11_S2_b.tex`, DEVIATION — missing `\in \N` on `j, M, \mathfrak g, \sigma`)

In `Formalism.ExponentWindows.E` (`Formalism/DistinguishedUnitIdeals/StatementE.lean:32-40`):
```lean
def Lat.IsTr (L : Lat B n V) (c : ZMod n) (j M g sig : ℕ) (z τ : V) : Prop :=
  τ ∈ L.pull c j ∧ ∃ (K : ℕ) (v : V), v ∈ sm X (L.N c) ∧
    (L.γ c v - v) - B.lc ^ K • z ∈ sm (X ^ M) (L.N c) ∧
    B.lc ^ K • τ - B.lc ^ sig • L.phiIt c j v ∈ sm (B.ff j M g) (L.pull c j)
```
Here `j, M, g, sig : ℕ`. Writing `"integers $j,M,\mathfrak g,\sigma$"` in `(d)` omitted non-negativity (`\in\N`), without which `p^\sigma`, `X^M`, `\Xi`, and `\varphi^{(j)}_c` are undefined.

Correction (`P11_S2_b.tex:181`): changed `Fix also integers $j,M,\mathfrak g,\sigma$` to `Fix also integers $j,M,\mathfrak g,\sigma\in\N$`. (Definition; no proof.)

---

### `P11.S2.R07.L6` (`P11_S2_b.tex`, DEVIATION — unnecessary restriction in `(b)`)

In `Formalism.ExponentWindows.E.RhoFun` (`Formalism/DistinguishedUnitIdeals/StatementE.lean:111-116`):
```lean
def RhoFun : Prop :=
  ∀ (O : Type) [CommRing O] (B : Base O) (n : ℕ) [NeZero n] (j M g sig : ℕ)
    (V V' : Type) [AddCommGroup V] [Module (PowerSeries O) V] [AddCommGroup V']
    [Module (PowerSeries O) V'] (L : Lat B n V) (L' : Lat B n V') (h : LatHom L L')
    (c : ZMod n) (w : V) (y z : ZMod n → V), L.IsRho c j M g sig w y z →
      L'.IsRho c j M g sig (h.f w) (fun i => h.f (y i)) (fun i => h.f (z i))
```
`RhoFun` requires neither `B.Good j M g` nor `c ∈ Cu.cuts`, which are assumed in the lemma header for `(a)` and `(c)`.

Correction (`P11_S2_b.tex:211`): added `\textup{(}This holds without assuming the base is $(j,M,\mathfrak g)$-good or $c\in\mathrm{Cu}$.\textup{)}` to `(b)`. Proof needs no repair.

---

### `P11.S2.R07.L9` (`P11_S2_b.tex`, DEVIATION — omitted `0 \le k_0`, `0 \le k`)

In `Formalism.ExponentWindows.E.PPval` and `ArcLiftOfLocalizationData` (`Formalism/DistinguishedUnitIdeals/ArcLiftOfLocalizationData.lean:143-168`):
```lean
def PPval {O : Type} [CommRing O] (ℓ kap : ℕ) (PP PP' : Polynomial O) : Prop :=
  ∃ (k : ℕ) (ε : Oˣ), k ≤ 2 * kap ∧ PP.eval 1 * PP'.eval 1 = (ε : O) * (ℓ : O) ^ k
...
    PPval B.ℓ kap PP PP' →
    ∀ w, L₂.Wc Cu abelian₂ c w → ∃ (w' : V₁) (k : ℕ) (ε : Oˣ), k ≤ 2 * kap ∧
      L₁.Wc Cu abelian₂ c w' ∧
      h.f w' - C ((ε : O) * (B.ℓ : O) ^ (2 * sig + 2 * a₀ + rr + k)) • w ∈ sm X (L₂.N c)
```
Printed `(Y14)` and conclusion omitted `k_0 \in \N` and `0 \le k`, even though `p^{k_0}` requires `k_0 \ge 0` in general `\cO` and `(Z4)` of `L8` requires `0 \le k \le 2\kappa`.

Correction (`P11_S2_b.tex:319-320`): added `k_0 \in \N` in `(Y14)` and `0 \le k \le 2\kappa` in the conclusion. Proof needs no repair.

---

### `P11.S2.R07.L10` (`P11_S2_b.tex`, WRONG — false `(W5),(W6)` and ill-defined/false `(W10)`)

Lean evidence (`Formalism/SharpRestriction/LevelLetterCocycles/WachCoordinates.lean:210-267` and `Formalism/SharpRestriction/LevelLetterCocycles/CrystallineLiftingEveryOrdering.lean:51-62, 99-151`):

```lean
def HerrCocycleAtLetter (T : LocLat G Qp LL O) (M : ℕ) (c : ZMod n) (x : ZΔ W T) : Prop :=
  InLetter W T c (x : W.DD T × W.DD T).1 ∧
    W.γD T W.gamK (x : W.DD T × W.DD T).1 - (x : W.DD T × W.DD T).1 ∈
      mulSet W T (W.π₀ ^ M) (W.NΔ T) ∧
    (x : W.DD T × W.DD T).2 ∈ mulSet W T (W.π₀ ^ M) (W.NΔ T)

def F1 : Prop :=
  ∀ (h M : ℕ), h < (PD.p - 1) * M →
  (∀ (T : LocLat G Qp LL O), IsCrys PD T.ρ →
    (∀ τ : K →ₐ[Qp] LL, JumpsInV PD T.ρ τ (Set.Icc (-(h : ℤ)) h)) →
    ... ∧
    (∀ (c : ZMod n) (x : ZΔ W T), HerrCocycleAtLetter W T M c x →
      (x : W.DD T × W.DD T).1 ∈ mulSet W T (W.π₀ ^ M) (W.NΔ T) → W.clK T x = 0) ∧
    (∀ (c : ZMod n) (x₁ x₂ x₃ : ZΔ W T),
      HerrCocycleAtLetter W T M c x₁ → HerrCocycleAtLetter W T M c x₂ → HerrCocycleAtLetter W T M c x₃ →
      (x₃ : W.DD T × W.DD T).1 = (x₁ : W.DD T × W.DD T).1 + (x₂ : W.DD T × W.DD T).1 →
      W.clK T x₃ = W.clK T x₁ + W.clK T x₂)) ∧
  (∀ (T T' : LocLat G Qp LL O) (F : LatHom T.L T'.L), IsCrys PD T.ρ → IsCrys PD T'.ρ →
    (∀ τ : K →ₐ[Qp] LL, JumpsInV PD T.ρ τ (Set.Icc (-(h : ℤ)) h)) →
    (∀ τ : K →ₐ[Qp] LL, JumpsInV PD T'.ρ τ (Set.Icc (-(h : ℤ)) h)) →
    ∀ (c : ZMod n) (x : ZΔ W T) (x' : ZΔ W T'),
      HerrCocycleAtLetter W T M c x → HerrCocycleAtLetter W T' M c x' →
      (x' : W.DD T' × W.DD T').1 = W.map F (x : W.DD T × W.DD T).1 →
      W.clK T' x' = F.H1map (W.clK T x))

def F2 : Prop :=
  ∀ (h M : ℕ), h < (PD.p - 1) * M →
  ∀ (T : LocLat G Qp LL O), IsCrys PD T.ρ →
    (∀ τ : K →ₐ[Qp] LL, JumpsInV PD T.ρ τ (Set.Icc (-(h : ℤ)) h)) →
    ∀ (c : ZMod n) (x : ZΔ W T), HerrCocycleAtLetter W T M c x →
      (∃ Λ : LetA O n, IsPs W Λ ∧ Λ • (x : W.DD T × W.DD T).1 ∈ W.NΔ T) →
      W.clK T x ∈ latticeFiniteCohomology PD T.L
```

1. **In `(W5)` and `(W6)`**: dropping `(\gamma-1)y, z \in \pi_0^M N^\Delta` (and in `(W6)` also `h < (p-1)M` and crystalline/jump bounds) rendered both false: for `T = \mathbf 1` with `N(\mathbf 1) = A^+_K e`, `(y, z) = (0, e)` is a `\Delta`-invariant Herr cocycle supported at any letter with `y = 0 \in \pi_0^M N^\Delta`, yet its class in `H^1(G_K, \cO) \cong \mathrm{Hom}(G_K, \cO)` is non-zero and ramified (hence not `0` and not in `\Hf(\mathbf 1)`).
2. **In `(W10)`**: `Realised2` (`CrystallineLiftingEveryOrdering.lean:51-61`) assumes `(E1)–(E4)` and builds only `BrData2` / `BrProps2` (`FinalArc`), NOT `(Y1)–(Y14)` of `L9`. Clauses `(Y12)–(Y14)` involve `\varrho, e_{\mathrm{in}}, \kappa`, which are not defined without `(\beta^\pm_1, \beta^\pm_2)` of `(E5)`, and `(Y13)` (`ConstLift` with exponent `2e_{\mathrm{in}}`) requires the word condition `(E6)` (`realised_of` + `ThmEFinal.primArc`). Notice the conclusion and proof of `L10` (and `res:P11.S2.R07.LedgerReal`) already apply `(W10)` only under `(E1)–(E6)`.

Correction (`P11_S2_b.tex:360-365`): restored `h, M \in \N` (`h < (p-1)M`), crystalline jump bounds `[-h, h]`, and the `HerrCocycleAtLetter` hypothesis (`(\gamma-1)y, z \in \pi_0^M N^\Delta`) in `(W5)` and `(W6)`, and changed `(E1)–(E4)` to `(E1)–(E6)` (with `\varrho, e_{\mathrm{in}}, \kappa` of `D2(f)`) in `(W10)`. Steps (1)–(4) and `LedgerReal` remain valid without proof repair.

---

### `P11.S2.R07.L11` (`P11_S2_b.tex`, DEVIATION) and `P11.S2.R07.L12` (`P11_S2_b.tex`, WRONG)

Lean roots:
- `Formalism.MainNotions.WachCoordinates.Br.crystalline_lifting_second_form` (`Formalism/SharpRestriction/LevelLetterCocycles/CrystallineLiftingEveryOrdering.lean:159-184`): assumes `BrHyp2 W Cc`.
- `GlobalTheory.T.localLifting_theoremE_hypotheses_admitted` → `GlobalTheory.AdmThmE.admitted_all` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/LocalLiftingTheoremEHypothesesAdmitted.lean:18-31`) → `WachCoordinates.admitted D HW F Cm 10` (`Formalism/SharpRestriction/LevelLetterCocycles/WachCoordinates.lean:359-362`), from which `LocalTheoremOfInputs.lean:38-85` builds `BrHyp2` and `Realised` / `ThmEFinal.primArc` yields `(W1)–(W10)`.

Both results cross-reference `L10`: before our fix to `L10`, `L11` inherited the ill-defined `(W10)` and weakened `(W5),(W6)` (`DEVIATION`; also `(W2)` omits the unused `G_{K,s}`-component `p2a` of `BrHyp2.herr`), while `L12` directly asserted as a theorem that `(W5),(W6),(W10)` of `L10` hold (`WRONG` prior to repair). Repairing `(W5),(W6),(W10)` in `L10` simultaneously resolves both `L11` and `L12`, matching their existing proofs and `LedgerInputs`.
