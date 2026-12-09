# Referee 4 report: `P9_S7_d` (independent check of the third closing pass, 9 Dec 2026)

Scope: the 15 results listed in the assignment (`res:P9.S7.R15.L6`, `L7`, `L7.Rem`, `L8`, `L8.Rem`, `L10`--`L19`). Blind unfolding first (sig/src of every first root and of every structure and predicate the statements use: `BdryChart`, `BdryChart.IsVal`, `BdryChart.IsRiem`, `IsHodgeGram`, `hermForm`, `IsHolPts`, `LieModel`, `SAB`, `SABMap`, `LogPeriods`, `logCover`, `expCover`, `punct`, `logSize`, `PeriodPolydisc`, `FB`, `rhoH`, `transH`, `IsMapOf`, `IsIso`, `GermSys`, `HFree`, `HChar`, `IsCptGen`, `Cpt`, `PowFns`, `GeomPF`, `FibPF`, `ACurve`, `IsBun`, `deg`, `quot`, `ConjData`, `HodgeLat`, `HodgeLat.DegZero`, `detLat`, `Lat.IsFrameAt`, `FibreCurve`, `FibreCurve.HasDeg`, `NumTrivMod`, `IsAdapted`, `freeLattice`, `kerFil`, `eigenQuot`, `IsLatticeBasis`, `CptOver`, `CptOver.IsGeom`, `Model`, `FlatOnModel`, `IsLineGenOn`, `IsCoeffAt`, `Represents`, `ValAt`, `IsLineFn`, `FlatLineGenerator`, `FlatLineGeneratorComponent`), then comparison with the printed text.

Build after repair: `python build_section.py .../P9_S7_d.tex --name P9_S7_d_ref4`: OK, 53 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 60 undefined-reference warnings (30 distinct labels), all to labels of other files present in `label_index.tsv`. ASCII only, CRLF line ends kept (checked by the edit script). Pre-edit copy: `build/scratch_ref4_P9_S7_d/P9_S7_d.before_ref4.tex`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P9.S7.R15.L10` | `GlobalTheory.CompanionTheory.Ar.Flat.exists_logPeriods_isRiem` | EXACT | all fields of `BdryChart`, `IsRiem`, `IsVal`, `LogPeriods` rendered; `sigma (baseKA l).rho = H.rt0` is printed as sigma(rt_0) = rt_0 (correct: `baseKA.rho` is rt_0 in K_A) | none to the statement; definition (a) now spells out "Hodge Gram matrix" (`IsHodgeGram`: polarised complex abelian variety as the fibre, Appell--Humbert matrix, uniformising coordinates), which was only loosely defined in (c) of the earlier notions |
| `res:P9.S7.R15.L11` | `GlobalTheory.CompanionTheory.Ar.Flat.logPeriods_subframe_det_bounds` | EXACT | stronger form "N = m" is correctly proved (`refine ... k ...` in the Lean proof) | none |
| `res:P9.S7.R15.L12` | `GlobalTheory.T.hodge_gram_bound_near_boundary` | EXACT | -- | none (see L10 for the definition anchor) |
| `res:P9.S7.R15.L13` | `GlobalTheory.T.primitive_derivation_pairing` | EXACT | -- | none |
| `res:P9.S7.R15.L14` | `GlobalTheory.T.exists_free_basis_of_kernel_rank_le_norm_valuation` | EXACT | Lean fixes `RingOfIntegers.basis E`; the printed "a fixed Z-basis" is equivalent (freeness is basis-independent) | none |
| `res:P9.S7.R15.L15` | `GlobalTheory.T.germ_system_height_free` | EXACT | hypotheses (i) `PowFns`, (ii) `HChar`, (iii) `FibPF` for every prime vanishing in kappa(q), `IsCptGen`, star = bar all present | none |
| `res:P9.S7.R15.L16` | `GlobalTheory.T.split_hermitian_generators_exist` | EXACT | -- | none |
| `res:P9.S7.R15.L17` | `GlobalTheory.T.eigen_line_p_adic_bound` | DEVIATION | the conclusion "numerically trivial" uses det(H_sigma, u), never defined on the page (`detLat`) | definition (b) now defines det(H_sigma, u)_q as the R_q-span of det A over all A making (sum_j A_ij u_j)_i an R_q-basis of (H_sigma)_q, as `detLat`/`Lat.IsFrameAt` |
| `res:P9.S7.R15.L18` | `GlobalTheory.T.valuation_lattice_matrix_reduction` | EXACT | -- | none |
| `res:P9.S7.R15.L19` | `GlobalTheory.T.cm_type_valuation_embedding` | EXACT | quantifier order (exists gamma before forall W ...) correct | none |
| `res:P9.S7.R15.L7` | `GlobalTheory.T.flat_zero_from_resolution_and_gaga` | DEVIATION | "flat on Z" = `IsLineFn` and `IsLineGenOn` and `Represents`; the third clause was only the undefined word "represented" | the parenthetical of (i) now states `Represents` (bases b_1, b_2 regular at the centre of y with values v, w; a_0 = alpha wedge b_1, b_0 = kappa wedge b_2; alpha/kappa regular at the centre and specialising to phi_F(y, v, w)) |
| `res:P9.S7.R15.L7.Rem` | (none) | EXACT | accurate: L10--L12 prove the estimate (their proofs found sound) | none |
| `res:P9.S7.R15.L8.Rem` | (none) | WRONG | claims all inputs of L8 are proved in L13--L19; the conjugate filtration datum in Step 3 of L17 is not | rewritten: names the exception and points to the Ledger `res:P9.S7.R15.L17.Rem` |
| `res:P9.S7.R15.L6` | (none) | WRONG | "All three subsystems are proved on the page" is false for L8 (through L17) | rewritten accordingly |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| `res:P9.S7.R15.L17` | OPEN | blocker (outline at the essential step) | Step 3 obtains the conjugate filtration datum D from "the characteristic-ell_0 Verschiebung/Frobenius structure on power-free fibres" with pointers only. In Lean `germ_family` needs `ConjInj Bk p` at every place, supplied by `GlobalTheory.T.fibre_power_free_conj_injective` -> `PositivityTheory.HtPt.Cf.fib_inj` -> `PositivityTheory.HtPt.Cocp.tanpf_inj` (dom 249) and `PositivityTheory.HtPt.Ce.geompf_tan` (dom 59); `family_hodge_lattice_data` builds the `ConjData` (cone 573). None of this is on the page. | Step 3 now says the step is not proved here; Ledger `res:P9.S7.R15.L17.Rem` added directly after the proof, with what is open and the Lean entry points and sizes |
| `res:P9.S7.R15.L15` | REPAIRED | major | Step 1 described the gauge series and the bilinear extraction, but omitted the step that makes the adjointness gauge identity exact: `FrGauge.frame_gauge` (dom 253) uses `abelian_quotient_line_bundle_gauge` (a unit u on G_x x G_x), `abelian_quotient_gauge_unit` (u = 1 on both axes) and `unit_trivial_on_both_axes` (u = 1) before `abelian_quotient_gauge_relation` | Step 1 now writes this argument (Rosenlicht: units on the connected group G_x x G_x are constants times characters). Minor additions: the mechanism of T(z) (adjointness pairing on ker[a] x ker[a-bar], first-order points), and descent of freeness from k to kappa(q) before Nakayama |
| `res:P9.S7.R15.L8.Rem` | REPAIRED | major | false "proved above" claim (see statement audit) | rewritten |
| `res:P9.S7.R15.L6` | REPAIRED | major | false "all proved on the page" claim | rewritten |
| `res:P9.S7.R15.L10` | SOUND | -- | sketch with every intermediate statement on the page; checked the coisotropy count (lambda(T_N) fills the kernel of Lambda/N -> Hom(W/NW, Z/N), so W-perp is in W + N Lambda) and saturation against `exists_logPeriods_isRiem`, `lattice_family_local_sections`, `torsion_periods_finite_quotient`, `period_set_closed` | none |
| `res:P9.S7.R15.L11` | SOUND | minor | (1) "T_j fixes e_i" and "T_j is an isometry" were unjustified (Lean `Frame.T_fix` via `P_injective`, `Frame.T_isometry`); (2) "finite nonzero limit" lacked its reason (Lean `PuncturedExpOrder.Statement`). Redone: Siegel relation A H A* = (Im tau)^{-1}, tau(w + 2 pi i e_j) = tau(w) + B_j, the Loewner bounds, K and N = m | one clause each added |
| `res:P9.S7.R15.L12` | SOUND | -- | constants rho_0 rho', gamma_0 = 1 + n log(1/rho_0), K = K' pi^m gamma_0^N match `hodgeGram_det_log_bounds` | none |
| `res:P9.S7.R15.L13` | SOUND | minor | typo "dim A = p dim B < dim A"; the derivation-rank lemmas were cited without their mechanism (Lean `DerivFree.finrank_and_vanishing`: s with Ds = 1, (ker D)^p ~ A* via sum c_i s^i; `PowerDerivation.finrank_eq_and_derivation_eq_zero`: same with w_0) | typo fixed; mechanism added in two parentheses |
| `res:P9.S7.R15.L14` | SOUND | -- | checked the generalised-eigenspace count dim ker(pi on G_j) >= r, the sum <= r f, and the CRT/Nakayama step against `kernel_rank_algebraic_bound` | none |
| `res:P9.S7.R15.L16` | SOUND | -- | checked the Frobenius degree multiplication, the idempotent vanishing and the filtration count against `DegCurve.deg_quot_eq_zero`; the splitting hypothesis is not needed by the printed argument (harmless) | none |
| `res:P9.S7.R15.L18` | SOUND | minor | "(U_1..U_N) is a V_w-basis up to a V_w-unimodular transition" is inaccurate: the lifts of v_i differ from U_i by elements of ker g_tau with possibly non-integral coefficients; the transition has determinant 1, which is all that is used | sentence corrected |
| `res:P9.S7.R15.L19` | SOUND | -- | separating idempotent, monogenic block, g_s, r(s) = rk(s o bar), and the transfer to L18's hypotheses checked against `ExG.targetO` | none |
| `res:P9.S7.R15.L7` | SOUND | minor | Step 3 now uses L12 correctly (both frames, |h|^{+-1} <= K l^N); the linear independence at 0 of the frame values is from `flat_unit_along_families`, not `exists_model_chart` alone (pointer slightly misattributed, left) | none |
| `res:P9.S7.R15.L8` | SOUND | minor | Steps 1 and 3 checked (d_R in R_{q_1} by normality; det B = det P / det Q; L19 applied with A = A' B_K^{-1} gives det A' det Q_K = eps gamma det P_K). Step 2 (constancy of the order on the connected special fibre) is a sketch with pointers (`line_degree_special_fibre`, dom 28). Depends on L17 (Ledger) | none |
| `res:P9.S7.R15.L7.Rem` | SOUND | -- | accurate note | none |

### Verbatim Lean evidence (pasted from `rhq.py`)

L17 Step 3 (the unproved step):
```lean
[theorem] GlobalTheory.T.fibre_power_free_conj_injective  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/FibrePowerFreeConjInjectiveStatement.lean:10-12, dom=3)
    10| theorem _root_.GlobalTheory.T.fibre_power_free_conj_injective : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) [StarRing (𝓞 E)], (∀ a : 𝓞 E, star a = H.bar a) → ∀ (X0 : Scheme.{0}) (t : SAB H X0), PowFns t → ∀ (k : Type) [Field k] (p : ℕ) [Fact p.Prime] [CharP k p] (x : Sp k ⟶ X0) (d : ℕ) (g : GermAt t x d), FibPF t (x (IsLocalRing.closedPoint k)) → ConjInj g.B p
[theorem] PositivityTheory.HtPt.Cocp.tanpf_inj  (Development/WeilBound/CoreStatements/HodgeTatePoints/CocpMain.lean:85-87, dom=249)
```
`ConjInj` and `alpha` (`Development/AutomorphicSpectrum/Definitions/CommutativeAlgebra/GermComp1ZeroPointLeft.lean`):
```lean
    47| def alpha (B : FB R d O) (p : ℕ) : (Fin d → R) →ₗ[R] (Fin d → R) × (Fin d → R) :=
    48|   LinearMap.prod (Matrix.toLin' (hw B p)) (Matrix.toLin' (am B p).transpose)
   104| def ConjInj (B : FB R d O) (p : ℕ) : Prop := Function.Injective (alpha B p)
```
```lean
   224|       IsMapOf (Γ.C.v i).valuationSubring.subtype Bi BK ∧ IsMapOf (IsLocalRing.residue _) Bi Bk ∧ ConjInj Bk p ∧
   252|     obtain ⟨Bk, mk, hk⟩ := exists_residue_germ E H hbar X t hpow _ d gi p hp (by rw [ex]; exact hf)
```
(`germ_family`, `FibreCurveGermPowers.lean`; `fibre_curve_germ_powers` cone 2375, `family_hodge_lattice_data` cone 573, `fibre_power_free_conj_injective` cone 2261.)

L15 Step 1 (the omitted rigidity):
```lean
    36|   obtain ⟨u, hu⟩ := GlobalTheory.T.abelian_quotient_line_bundle_gauge E H hstar X t k p x Q d d' g gB w hw a wL wB hwL hwB
    37|   obtain ⟨h0, h1⟩ := GlobalTheory.T.abelian_quotient_gauge_unit E H hstar X t k p x Q d d' g gB w hw Qs hc hQ a wL wB hwL hwB hrL hrB u hu
    38|   obtain rfl := GlobalTheory.T.unit_trivial_on_both_axes E H hstar X t k p x Q d g u h0 h1
    39|   have hrel := GlobalTheory.T.abelian_quotient_gauge_relation E H hstar X t k p x Q d d' g gB w hw Qs hc hQ lam hlam a wL wB hwL hwB hrL hrB hu
```
(`GlobalTheory.CompanionTheory.Ar.Flat.FrGauge.frame_gauge`, dom 253.)

L7 statement (the undefined clause):
```lean
   121| def Represents (Y : Model Xo c β) (U : Set (Xo.XF c)) (τ : E →+* ℂ) {Ω : Type} [Field Ω] {ξ : Sp Ω ⟶ Y.X}
   122|     {V : Type} [AddCommGroup V] [Module Ω V] (M : LieModel Y.t.G ξ V) (a : ⋀[Ω]^D.p V) (b : ⋀[Ω]^D.q V)
   123|     (φ : FrameFn Xo c) : Prop :=
   124|   ∀ (F : Type) [Field F] (βF : c.F →+* F) (y : Sp F ⟶ Xo.XF c) (v : Vecs y D.p) (w : Vecs y D.q)
   125|     (b₁ : Fin D.p → V) (b₂ : Fin D.q → V) (α κ : Ω), IsFramed U τ βF y v w →
   126|     a = α • exteriorPower.ιMulti Ω D.p b₁ → b = κ • exteriorPower.ιMulti Ω D.q b₂ →
   127|     (∀ i, ∃ v', M.ValAt (y ≫ Y.j) (b₁ i) v' ∧ SameVec Y y (v i) v') →
   128|     (∀ j, ∃ w', M.ValAt (y ≫ Y.j) (b₂ j) w' ∧ SameVec Y y (w j) w') →
   129|     ValAt ξ (y ≫ Y.j) (α / κ) (φ F y v w)
```

L17 statement (the undefined object):
```lean
    15| def detLat {F : Type} [AddCommGroup F] [Module Ω F] (L : Lat ξ F) {r : ℕ} (u : Fin r → F) : Lat ξ Ω := fun p =>
    16|   Submodule.span (regAt ξ p)
    17|     {t | ∃ A : Matrix (Fin r) (Fin r) Ω, L.IsFrameAt (fun i => ∑ j, A i j • u j) p ∧ t = A.det}
    21| def IsFrameAt (L : Lat ξ E) {r : ℕ} (b : Fin r → E) (p : Cpt ξ) : Prop :=
    22|   LinearIndependent Ω b ∧ L p = Submodule.span (regAt ξ p) (Set.range b)
```

## LEDGER REMARKS

- One remark titled "Ledger" in the file after this pass: `res:P9.S7.R15.L17.Rem` (new; placed directly after the proof of L17, where the gap is). It states exactly what is open: (a) injectivity of the conjugate map alpha = (hw, am^T) of the residue biextension at every place of a special-fibre curve (power-free fibre), `fibre_power_free_conj_injective` through `tanpf_inj` (about 250 own declarations) and `geompf_tan` (about 60), entering through `fibre_curve_germ_powers` (about 40); (b) exactness, as bundles, of the Hodge and conjugate sequences, `family_hodge_lattice_data` (cone about 570, mostly shared).
- Restored: this is the open part of item (b) of the former Ledger `res:P9.S7.R15.L8.Rem` (numerical triviality of det(H_sigma)), which the third pass had marked as proved. `res:P9.S7.R15.L8.Rem` stays a Note (L8's own proof is complete modulo the cited L17) but now points to the Ledger; `res:P9.S7.R15.L6` corrected likewise.
- Inherited items resolved and verified: former `res:P9.S7.R15.L7.Rem` (boundary Hodge--Gram estimate) by L10--L12; former `L8.Rem` (a) (construction and stalkwise freeness of H) by L13--L15 and Steps 1--2 of L17 (after the L15 repair); former `L8.Rem` (c) (uniform CM-type constant and DVR comparison) by L18, L19 and Step 3 of L8.

## CHANGED BY THE REFEREE

res:P9.S7.R15.L7
res:P9.S7.R15.L17
res:P9.S7.R15.L17.Rem
res:P9.S7.R15.L8.Rem
res:P9.S7.R15.L6

(L17's printed text is unchanged; the definition it uses, item (b) before L13, now defines det(H_sigma, u). Proof texts changed without statement change: L11, L13, L15, L17 (Step 3 flag), L18; definition (a) before L10 gained the meaning of "Hodge Gram matrix".)

## REQUESTS TO OTHER FILES

- Generated index files (`P16_S13_c.tex`, `P16_S15.tex`, `reviews/ledger_index.md`, `reviews/label_index.tsv`): add `res:P9.S7.R15.L17.Rem` (remark, "Ledger") as an open Ledger item; `res:P9.S7.R15.L8.Rem` and `res:P9.S7.R15.L7.Rem` remain Notes.
- `P9_S6_c.tex`: `res:P9.S6.R11.L14`--`L17` prove the same boundary Hodge--Gram estimate with the same Lean roots as `res:P9.S7.R15.L10`--`L12` (`hodge_gram_bound_near_boundary`, `hodgeGram_det_log_bounds`). The chief editor may wish to keep one copy and cross-reference the other.
- Citation from memory to verify: Rosenlicht's theorem on units of connected algebraic groups (used in the L15 repair) is cited by name only, without a bibliographic number.
