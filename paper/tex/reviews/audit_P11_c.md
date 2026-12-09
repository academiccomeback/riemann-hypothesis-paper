# Statement audit, batch P11_c

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P11_S2_f.tex` (12 non-Ledger `res:` results: 10 core + 2 non-Ledger remarks `P11.S2.R26.D2rem`, `P11.S2.R26.rem`; excludes Ledger remark `P11.S2.R26.ledger`), `E:/Riemann Hypothesis/paper/tex/sections/P11_S3_a.tex` (5 results), `E:/Riemann Hypothesis/paper/tex/sections/P11_S3_b.tex` (15 non-Ledger `res:` results: 14 core + 1 non-Ledger remark `P11.S3.R09.L14`), and `E:/Riemann Hypothesis/paper/tex/sections/P11_S3_c.tex` (8 results). Total: **40** non-Ledger `\label{res:...}` results (37 theorem/proposition/lemma/definition/construction items + 3 non-Ledger `res:` remarks).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), queried through `rhq.py sig/src/file`.

Totals: **EXACT 31** (28 core + 3 non-Ledger remarks), **DEVIATION 9**, **WRONG 0**, **NOT CHECKED 0**.
Statements corrected: **9** (`P11.S2.R26.L2`, `P11.S2.R26.L3`, `P11.S3.R03`, `P11.S3.R09.L7`, `P11.S3.R09.L8`, `P11.S3.R09.L9`, `P11.S3.R09.L10`, `P11.S3.R09.L13`, `P11.S3.R05`), plus supporting section convention/preamble edits in `P11_S3_a.tex` (adding $0\cdot\infty=\infty\cdot 0:=0$) and `P11_S3_b.tex` (broadening the module action convention before `P11.S3.R09.L7`).
Proofs needing repair: **none** (`needs_proof_repair = []`; `P11.S2.R26.L3`'s Reality assertion is already covered by the existing Ledger remark `res:P11.S2.R26.ledger`~(i) immediately following its proof, and all proof updates for the other 8 corrected deviations are short and complete in-place).

Edited files: `P11_S2_f.tex`, `P11_S3_a.tex`, `P11_S3_b.tex`, `P11_S3_c.tex`. All four recompile cleanly under `build_section.py ... --name <key>_audit`:
- `P11_S2_f_audit`: 16 pages, undefined control sequences: 0, multiply defined labels: 0 (13 cross-file undefined references).
- `P11_S3_a_audit`: 12 pages, undefined control sequences: 0, multiply defined labels: 0 (20 cross-file undefined references).
- `P11_S3_b_audit`: 17 pages, undefined control sequences: 0, multiply defined labels: 0 (20 cross-file undefined references).
- `P11_S3_c_audit`: 13 pages, undefined control sequences: 0, multiply defined labels: 0 (34 cross-file undefined references).

Backups of the four files prior to edits: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P11_c/*.orig`.

Verdict rubric: **EXACT** = matches the cited Lean root(s), or prints a strictly stronger / unbundled form proved in print (including discharging published Lean hypotheses from Appendix A). **DEVIATION** = differs from the first Lean root (e.g., narrower special case, excess hypotheses in shared preamble, omitted first root / downstream wrapper, or missing quantifier/totality convention) while remaining mathematically true. **WRONG** = false, ill-defined on part of its range, or contradicted by Lean.

## 1. Table

### P11_S2_f

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S2.R26.D1 | `Formalism.BasicNotions.Loc.CaseA` | EXACT | matches `CaseA`, `Good`, `IK`, `PeriodData`, `IsCrys`, `multV`, `Lattice`, `latticeFiniteCohomology`, `Standing`, `twCoef` (`Ks K 1` matches $K(\mu_\ell)$) | none |
| P11.S2.R26.D2 | `Formalism.MainNotions.tableLineDegreeTwo.PositionHyps` | EXACT | matches `PositionHyps`, `TopHyp`, `jTil`, `resPoly`, `IsFull`, `FullRep`, `AdmQ`, `actExt`, `kerExt`, `IsAdmCoc`, `TopData`, `TopData.dsum` | none |
| P11.S2.R26.D2rem | (remark) `GlobalTheory.AdmLoc.Full` | EXACT | accurately describes `NumericalData` (`U^{lw}`, `U^{cl}`, `B`, `ResidueAvoidance`) and alternative `Full` via semisimplification | none |
| P11.S2.R26.L1 | `GlobalTheory.AdmClosure.admissible_closed` | EXACT | combines `admissible_closed`, `stdAdm`, `admissibleLocalSituation_admissible_classes`, `cocycle_class_admissible`, `exists_equiv_stableLattice_integralCharacter` | none |
| P11.S2.R26.L2 | `GlobalTheory.AdmFinite.eq_zero_of_res` | DEVIATION | special case: preamble assumed a DVR with uniformiser $\lambda$ and finite residue field $\F_\lambda$; Lean `eq_zero_of_res` ((a)) takes any local ring $(\cO,\mathfrak m)$ (`[IsLocalRing O]`) with `Finite (O ⧸ m)` inside `hk` (and print proved it for any middle-exact functor $\Phi$, stronger than `C ⊗[O] -`), and `mem_range_of_bound` ((b)) puts `Finite (O ⧸ Ideal.span {lam})` inside `hk` | moved DVR/uniformiser $\lambda$ into (b); restated preamble for any commutative local ring $(\cO,\mathfrak m)$ with residue field $\Bbbk=\cO/\mathfrak m$; in (a) added $\Phi(0)=0$ and scoped $\mathscr B(\Bbbk)\subseteq\{0\}$ to `whenever \Bbbk is finite`, and in (b)(iii) to `if \F_\lambda is finite`; updated (a),(b) proofs accordingly |
| P11.S2.R26.D3 | `GlobalTheory.Models.ModTh` | EXACT | combines `ModTh`, `DFun`, `RingPG`, `ModPG`, `IsCyclotomic`, `ABC`, `EPoly`, `IsModel`, `IsExt`, `Repr`, `InZZ` and defines "attached to the top datum" (`TopSit.Real` data) | none |
| P11.S2.R26.L3 | `GlobalTheory.TopSteps.TopSit.Real` | DEVIATION | fault (c) / narrowed (a): `TopSit.Real` (existence of a residual realisation for every presentation of $\cO/\lambda\cO$) was omitted from the lemma statement (left only to `res:P11.S2.R26.ledger`~(i)); (a) stated only $H^0(G,\overline T)=0$ and $\Hom_G(\overline T,\F_\lambda(\bar\chi_{\rm cyc}))=0$, whereas `hom_to_characterLine_eq_zero` / `hom_chr_eq_zero` gives vanishing on every $\F_\lambda[G]$-submodule $A_1\subseteq\overline T$ to $\F_\lambda(\omega^{-e})$ ($-1\le e<\beta$) | prepended the Reality assertion (`TopSit.Real`, for $\F_\lambda$ and every presentation $\Bbbk$ of $\cO/\lambda\cO$, pointing to `res:P11.S2.R26.ledger`~(i)); broadened (a) to all submodules $A_1\subseteq\overline T$ and $-1\le e<\beta$ (already proved in `L3` proof of (a)) |
| P11.S2.R26.L4 | `GlobalTheory.TopVanish.vanish_of_real` | EXACT | stronger: omits Lean's published hypotheses `LocalTateDualityK`, `LocalEulerCharK`, `BlochKatoJumpDimension`, deriving them from Appendix A (`A.11.1`, `A.10.8`) | none |
| P11.S2.R26.L5 | `GlobalTheory.FiniteAdm.finAdm` | EXACT | matches `finAdm` / `finite_classes_subset_admissible_of_goodO` and `extCrys_of_tied` | none |
| P11.S2.R26.L6 | `GlobalTheory.UnramAdm.unramified_admissible` | EXACT | matches `unramified_admissible` / `unr_subset` and `exists_frobenius_gen_degree_hom_to_Zl` | none |
| P11.S2.R26 | `GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar` | EXACT | stronger: omits Lean's `BlochKatoLocal` (unused), `LocalTateDualityK`, `LocalEulerCharK` (discharged via Appendix A) | none |
| P11.S2.R26.rem | (remark) `GlobalTheory.T.exactLocalConditions_topCore` | EXACT | prose summary matching Theorem TOP and `res:A.10.8` | none |

### P11_S3_a

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S3.R01 | `Formalism.GaloisCohomology.LData` | EXACT | matches `LData`, `selPi`, `qzTw`, `Sha`, `shaLen`, `VV`, `ShaFinOdd`, `nuL`, `NData.vdel`; totality conventions documented in `rem:P11.S3.R01.conv` | none |
| P11.S3.R02 | `GlobalTheory.UnramHom.length_le_classNumber` | EXACT | stronger: omits `GlobalArtinReciprocity` (proved from `res:A.4.1`) and proves equality | none |
| P11.S3.R03 | `UpperTheory.KStar.sum_nuL_le` | DEVIATION | (d) (`WachTwistTheoremDeltaClause` / `powSubOneO`) quantifies over all `t : ℕ` (print omitted quantifier, reusing `C.1` fixed `t` from (a)) and allows $\ell=0$ in $\cO$ ($e_\cO=\infty$, requiring $0\cdot\infty=\infty\cdot 0:=0$ when `t ≤ 1`, which was absent from section conventions) | added `$0\cdot\infty=\infty\cdot0:=0$` to `Conventions of this section`; changed (d) and its proof to `for every integer \mathsf t\ge0` (avoiding fixed `t`) and noted the $\ell=0$ in $\cO$ check at $\mathsf t\le 1$ and $\mathsf t\ge 2$ |
| P11.S3.R04 | `Formalism.RepresentationBoundsCohomology.ringDataObjects.RingData` | EXACT | matches `RingData`, `RingDef`, `RingTop`, `RingInst`, `PrimHyp`, `AbsIrr`, `IdemHyp`, `DistinctEigenvalueCornerPerturbation`, `RingObjectsExist`, `blockPoly`, `vcc` (`Matrix.BlockTriangular` matches block upper triangular (T9)) | none |
| P11.S3.R06 | `Formalism.RepresentationBoundsCohomology.ringDataObjects.lemma_five_three_any_residue_field` | EXACT | matches `LemmaFiveThreeAnyResidueField`, `LemmaFiveThreeExtensionOfModule`, `lemma_five_three_holds`, `bigResidueExt`, `BlockRingDecompositionLemma`; hypothesis ordering documented in `rem:P11.S3.R06.order` | none |

### P11_S3_b

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S3.R09.L1 | `Formalism.NG.uElt` | EXACT | matches `uElt`, `uRep`, `coD0`, `coB1`, `coZ1s`, `H1z`, `resRep`, `resH1`, `unrH1`, `characterColumnKernelPairSetVariant`, `twRep`, `KO` | none |
| P11.S3.R09.L2 | `Formalism.NG.ycoc` | EXACT | matches `ycoc`, `Ymod`, `ColFreeJ`, `colGenJ`, `colRelJ`, `ColNNJ`, `yGen`, `nuGen`, `sigGen`, `sigmaZeroColumnGenerator`, `colPsi` | none |
| P11.S3.R09.L3 | `Formalism.NG.ycoc_mul` | EXACT | matches `ycoc_mul`, `yGen_mul`, `BR.rel`, `eq_zero_of_gens`, `colPsiKer`, `kerY` | none |
| P11.S3.R09.L4 | `Formalism.RepresentationBoundsCohomology.BR.InRho` | EXACT | matches `InRho`, `InRowRho`, `yY`, `annih`, `IsEquivMap` | none |
| P11.S3.R09.L5 | `Formalism.RepresentationBoundsCohomology.BR.InChi` | EXACT | matches `InChi`, `divBy` | none |
| P11.S3.R09.L6 | `Formalism.NG.columnJ` | EXACT | matches `columnJ`, `StatColumnJ` | none |
| P11.S3.R09.L7 | `Formalism.NG.cobColumn` | DEVIATION | special case via shared preamble: Lean `StatCobColumn` proves $\delta_\cO^2\eta=0$ for an arbitrary left $A$-module $M$ (with commuting $\cO$-action and $\mathbb T'$ acting through $A$), and `mid_bound` bounds $\Psi_M(H_M)\cap B^1(G,M)$ for $M=(K/\cO)^{\mathsf n}$ with any $\cO$-commuting left $A$-module structure (not requiring $A\to M_{\mathsf n}(\cO)$) | broadened preamble paragraph and `L7` statement to match `StatCobColumn` (any left $A$-module $M$) and `mid_bound` (any $\cO$-commuting $A$-action on $(K/\cO)^{\mathsf n}$) |
| P11.S3.R09.L8 | `Formalism.NG.colKer` | DEVIATION | special case via shared preamble: `StatColKer`, `StatColKerChiC`, `StatColKerChiOne` hold for $M=(K/\cO)^{\mathsf n}$ with any $\cO$-commuting left $A$-module structure, without needing $A\to M_{\mathsf n}(\cO)$ | fixed via the shared preamble paragraph edit before `L7` (no `A \to M_{\mathsf n}(\cO)` restriction on `L8`) |
| P11.S3.R09.L9 | `Formalism.NG.blockRhoAbs` | DEVIATION | neighbouring/more general statement: `L9` stated only the intermediate `lenChain` + `selRelax` bound, omitting `StatBlockRhoAbs`'s $M=(K/\cO)^{\mathsf n}$ coboundary and $\ker\Psi$ specialization yielding $+4\mathsf n(\#\mathcal V+1)v(\delta_\cO)$ (and arbitrary finite index type `ι`) | appended the `StatBlockRhoAbs` specialization clause (for $M=(K/\cO)^{\mathsf n}$ and any finite index set) and its 2-line proof at the end of `L9` |
| P11.S3.R09.L10 | `Formalism.RepresentationBoundsCohomology.BR.liftBound` | DEVIATION | special case: shared preamble assumed $M=(K/\cO)^{\mathsf n}$ via $A\to M_{\mathsf n}(\cO)$, whereas `L10` (`StatLiftBound`, `StatColRho`, `colChiC`, `colChiOne`) holds for any left $A$-module $M$ with commuting $\cO$-action (`(d)` over any commutative ring $\cO$); in `(a)`, `StatLiftBound` needs (R1)–(R3) only at the given index $l$ and weakens (R5) to $\Upsilon(\mathsf l_1)(\theta_\alpha)=0$ for all $\alpha$ | stated arbitrary left $A$-module $M$ with commuting $\cO$-action (`(d)` commutative ring $\cO$) and recorded in `(a)` the weakening to index $l$ and $\Upsilon(\mathsf l_1)(\theta_\alpha)=0$ (and noted this in the proof of `(a)`) |
| P11.S3.R09.L11 | `Formalism.RepresentationBoundsCohomology.BR.rowCup` | EXACT | matches `rowCup`, `StatRowCup`, `key_mul`, `cupKillAdm`, `rowRho`, `StatRowRho`, `annColength`, `matlis`, `rowTB` | none |
| P11.S3.R09.L12 | `Formalism.RepresentationBoundsCohomology.BR.qPlace` | EXACT | matches `qPlace`, `StatQPlace`, `unrOutside`, `unrS` | none |
| P11.S3.R09.L13 | `Formalism.RepresentationBoundsCohomology.BR.bridgeRho` | DEVIATION | excess shared hypotheses: shared preamble assumed $E^2=\delta E$, $e_1^2=e_1$, $\kappa^0_l(g)\in AE$ for all three parts; Lean `(b)` (`bridgeChiC` + `blockChiCLat`) does not assume $e_1^2=e_1$, and `(c)` (`bridgeChiOne` + `blockChiOneLat`) assumes none of $E^2=\delta E$, $e_1^2=e_1$, or $\kappa^0_l(g)\in AE$; also `bridge*` + `block*Full` hold for any $A$-action on $(K/\cO)^{\mathsf n}$ through which $\cO$ factors | scoped `\cO` acting through $A$ to `L13` preamble; moved $e_1^2=e_1$ into `(a)` only, and $E^2=\delta E$, $\kappa^0_l(g)\in AE$ into `(a)` and `(b)` only |
| P11.S3.R09 | `Formalism.RepresentationBoundsCohomology.ringDataObjects.displayFree` | EXACT | combines `displayFree` / `LocalToDisplayFree`, `InRho`, `InChi`, `collectAlt` | none |
| P11.S3.R09.L14 | (remark) `Formalism.RepresentationBoundsCohomology.ringDataObjects.LocalToDisplayFree` | EXACT | accurately documents residue field assumption, `ring data exist` cycle breaking, and `(T1)-(T6)` usage | none |

### P11_S3_c

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S3.R05.L1 | `Formalism.TruncatedSeriesCounting.TruncatedSeriesCountingIdentities.det_poly_statement` | EXACT | general subring `\mathbb S \subseteq A^Y` proves `det_poly_statement`, `DetPolyCore.core`, `blockPolyT`, `blockDet`, `BlockDetAlt.schur` | none |
| P11.S3.R05.L2 | `Formalism.RepresentationBoundsCohomology.ringDataObjects.splitPts` | EXACT | matches `splitPts`, `StatSplitPts`, `splitAlg`, `splitFibre` | none |
| P11.S3.R05.L3 | `Formalism.RepresentationBoundsCohomology.ringDataObjects.eMat` | EXACT | matches `eMat`, `idemKO`, `ontoSpan` | none |
| P11.S3.R05.L4 | `Formalism.RepresentationBoundsCohomology.ringDataObjects.ring_objects_of_matrix_data` | EXACT | formalizes construction part of `ring_objects_of_matrix_data` and component predicates | none |
| P11.S3.R05.L5 | `Formalism.RepresentationBoundsCohomology.ringDataObjects.ring_objects_exist` | EXACT | matches `ring_objects_exist`, `RingObjectsExist`, `RingDef`, `RingTop`, `RingInst` | none |
| P11.S3.R05.L6 | `Formalism.MainNotions.N.K.Norm.rN` | EXACT | matches `rN`, `normAt_rN`, `conjK_self`, `admG1_rN`, `rhoCont_of`, `continuity_normalized` | none |
| P11.S3.R05.L7 | `Formalism.MainNotions.N.K.Norm.design_normalized` | EXACT | stronger: omits the 3 unused clauses of `GoodCongruenceObjects` (documented in `rem:P11.S3.R05.L7`) | none |
| P11.S3.R05 | `Formalism.MainNotions.N.K.Final.theorem_n5_of_ring_inputs` | DEVIATION | fault (c) + redundant hypothesis in `(b)`: `theorem_n5_of_ring_inputs` proves the full downstream `GlobalLatticeIndexTheorem` (`res:P11.S3.R14`), whereas `R05` prints the intermediate ring-data construction/normalization package; in `(b)`, `design_normalized` already derives `(Id)` and `(Co)` from `IdempotentChoiceData` without needing $\pi\in Z$ | removed redundant $\pi\in Z$ from `(b)` (keeping parenthetical pointer to good congruence objects when $\pi\in Z$), and added a concluding sentence noting the formalization combines `(a)--(d)` with the remaining family hypotheses directly into `\cref{res:P11.S3.R14}` |

---

## 2. Details: DEVIATION

### P11.S2.R26.L2 (local ring vs DVR with finite residue field; $\Phi(0)=0$)

First root `GlobalTheory.AdmFinite.eq_zero_of_res` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ToAmbCoefH1EqCoefAmbToAmb.lean:16-54`) and companion `GlobalTheory.AdmFinite.mem_range_of_bound` (`lines 85-124`):

```lean
theorem eq_zero_of_res [IsLocalRing O] {m : Ideal O} (hm : m = IsLocalRing.maximalIdeal O) {C : Type} [AddCommGroup C] [Module O C]
    (A : ∀ (X : Type) [AddCommGroup X] [Module O X], Set (C ⊗[O] X))
    (hmap : ∀ (X X' : Type) [AddCommGroup X] [Module O X] [Finite X] [AddCommGroup X'] [Module O X'] [Finite X']
      (f : X →ₗ[O] X') (c : C ⊗[O] X), (c ∈ A X → f.lTensor C c ∈ A X') ∧
        (Function.Injective f → f.lTensor C c ∈ A X' → c ∈ A X))
    (hk : Finite (O ⧸ m) → ∀ c ∈ A (O ⧸ m), c = 0) :
    ∀ (N : ℕ) (X : Type) [AddCommGroup X] [Module O X] [Finite X], Nat.card X = N → ∀ c ∈ A X, c = 0
```

```lean
theorem mem_range_of_bound [IsDomain O] [IsDiscreteValuationRing O] {lam : O} (hl : Irreducible lam)
    {H : Type} [AddCommGroup H] [Module O H] [Module.Free O H] [Module.Finite O H] {F C : Submodule O H}
    (h : IsCompl F C) (A : ∀ (X : Type) [AddCommGroup X] [Module O X], Set (H ⊗[O] X)) ...
    (hk : Finite (O ⧸ Ideal.span {lam}) → ∀ (s : ℕ) (c : Fin s → H ⊗[O] (O ⧸ Ideal.span {lam})),
      (∀ a, c a ∈ A _) → IndepMod lam c → s ≤ Module.finrank O F)
```

Printed `L2` assumed upfront in its preamble that $\cO$ is a discrete valuation ring with finite residue field $\F_\lambda$. In Lean, `eq_zero_of_res` holds over any commutative local ring $(\cO,\mathfrak m)$ (`[IsLocalRing O]`) with `Finite (O ⧸ m)` only guarding `hk` (because when $X=0$, `C ⊗[O] 0 = 0` gives $c=0$ automatically, and when $X\ne 0$ is finite, embedding $O/\mathfrak m \cong S \hookrightarrow X$ forces $O/\mathfrak m$ finite); `mem_range_of_bound` likewise puts `Finite (O ⧸ Ideal.span {lam})` inside `hk`. Note also printed `(a)` proves a stronger conclusion than `eq_zero_of_res` by replacing `C ⊗[O] -` with an arbitrary middle-exact functor $\Phi$, so we added $\Phi(0)=0$ (satisfied by both `C\otimes -` and $H^1(G, M\otimes -)$) so the $Z=0$ base case needs no map $0\to\Bbbk$ when $\Bbbk$ is infinite. The proofs of `(a)` and `(b)` were updated in-place.

### P11.S2.R26.L3 (omitted first Lean root `TopSit.Real` and narrowed `(a)`)

First root `GlobalTheory.TopSteps.TopSit.Real` (`Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/ResBound.lean:62-74`) and `(a)` root `GlobalTheory.T.hom_to_characterLine_eq_zero` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/HomToCharacterLineEqZeroStatement.lean:8-10`):

```lean
def IsRes (k : Type) [Field k] [Algebra S.O k] : Prop :=
  Function.Surjective (algebraMap S.O k) ∧ ∀ x, algebraMap S.O k x = 0 ↔ S.Γ.lam ∣ x

def Real : Prop :=
  ∀ (k : Type) [Field k] [Algebra S.O k] [CharP k l], S.IsRes k →
    ∃ (R : RingPG k l) (ι : k⸨X⸩ →ₐ[k] k⸨X⸩), GlobalTheory.IndefiniteRowSideFullHecke.OnePlusPowerCharacters.IsCyclotomic R ι ∧
    ∃ (F : DFun R S.n S.G) (M : ModTh F S.D), ...
```

```lean
theorem _root_.GlobalTheory.T.hom_to_characterLine_eq_zero : ...
    ∀ (e : ℤ), -1 ≤ e → e < Dt.t → ∀ (A₁ : Ob k G) (j : (Fin A₁.m → k) →ₗ[k] (Fin M.T.m → k))
      (p : (Fin A₁.m → k) →ₗ[k] (Fin 1 → k)), IsHom A₁ M.T j → Function.Injective j → IsHom A₁ (chr (M.ω ^ (-e))) p → p = 0
```

Printed `L3` omitted the Reality statement (`TopSit.Real`, proved via `realD` and `real_of_presented`) from the lemma statement itself (only mentioning it inside `L3`'s proof and `res:P11.S2.R26.ledger`~(i)), and `(a)` stated only the $e=0$ ($H^0=0$) and $e=-1$, $A_1=\overline T$ special cases of `hom_to_characterLine_eq_zero` (even though `L3`'s proof of `(a)` already proved the full statement). Both were restored to the lemma statement, with Reality explicitly referencing `res:P11.S2.R26.ledger`~(i) directly after `\end{proof}`.

### P11.S3.R03 (missing `∀ \mathsf t \ge 0` quantifier, `C.1` letter `t`, and $0\cdot\infty=\infty\cdot 0=0$)

Root for `(d)` `Formalism.RepresentationBoundsCohomology.BR.WachTwistTheoremDeltaClause` (`Formalism/WachLatticeTwists/CoprimeLiftBounds/WachTwistTheoremDeltaClause.lean:19-28`):

```lean
def WachTwistTheoremDeltaClause : Prop :=
  ∀ (O : Type*) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (ℓ : ℕ), ℓ.Prime →
    ¬ IsUnit (ℓ : O) → ∀ s₀ : ℕ, 1 ≤ s₀ → (ℓ = 2 → 2 ≤ s₀) →
    ∀ x y u₁ : Oˣ, (x : O) - 1 = (ℓ : O) ^ s₀ * (y : O) → ∀ t : ℕ,
    let δO : O := ∏ i ∈ Finset.Ioo 0 t, ((u₁ : O) - (u₁ : O) * ((x⁻¹ ^ i : Oˣ) : O))
    let eO : ℕ∞ := Module.length O (O ⧸ Ideal.span {(ℓ : O)})
    IsDiscreteValuationRing.addVal O δO =
      eO * ((∑ i ∈ Finset.Ioo 0 t, (s₀ + padicValNat ℓ i) : ℕ) : ℕ∞) ∧
    IsDiscreteValuationRing.addVal O δO ≤ eO * ((t * s₀ + padicValNat ℓ t.factorial : ℕ) : ℕ∞)
```

Printed `(d)` omitted `∀ \mathsf t \ge 0`, reusing the `C.1` fixed rank letter `t` already used in `(a)` (`\log t`), and `Conventions of this section` lacked `0\cdot\infty=\infty\cdot 0:=0` needed when $\ell=0$ in $\cO$ ($e_\cO=\infty$) and $\mathsf t\le 1$ (empty product gives $v(1)=0$, empty sum gives $\infty\cdot 0=0$). Added the $\overline\N$ multiplication convention in `Conventions`, changed `t` in `(d)` and its proof to universally quantified `\mathsf t\ge 0`, and added the $\ell=0$ remark in `(d)`'s proof.

### P11.S3.R09.L7, L8, L10, L13 (shared module preamble `M = (K/\cO)^{\mathsf n}` via `A \to M_{\mathsf n}(\cO)`)

Roots:
- `Formalism.NG.StatCobColumn` (`Formalism/CharacterColumnKernels/StatementPsi.lean:81-94`): arbitrary `(M : Type*) [AddCommGroup M] [Module A M] [Module O M] [SMulCommClass A O M] [Module T' M] [IsScalarTower T' A M]`.
- `Formalism.NG.IdempotentNormalFormsRhoFacts.mid_bound` (`Formalism/CharacterColumnKernels/IdempotentNormalForms/LengthEqKerAddRange.lean:168-198`), `Formalism.NG.StatColKer` (`StatementColKer.lean:30-50`), `StatColKerChiC` (`CharacterColumnKernelEqualityForm.lean:12-24`), `StatColKerChiOne` (`lines 25-41`): take `(d : Type) [Fintype d] [Module A (d → KO O)] [SMulCommClass A O (d → KO O)]` (no `A →+* Matrix d d O` needed).
- `Formalism.RepresentationBoundsCohomology.BR.StatLiftBound` (`Statement.lean:89-104`), `StatColRho` (`lines 65-88`), `colChiC` (`SmulYGenEqZero.lean:58-79`), `colChiOne` (`lines 80-107`): take arbitrary `(M : Type*)` with `[Module A M] [Module O M] [SMulCommClass A O M]` (`colChiC`/`colChiOne` take only `[CommRing O]`). Furthermore `StatLiftBound` assumes `(R1)–(R3)` at the single index $l$ and replaces `(R5)` by `(∀ x : Fin j → KO O, (fun g : Dl => ∑ a, tens (κ a g) (x a)) ∈ LinearMap.range (colDO ...) → ∀ a, tens v₁ (x a) = 0)`.
- `L13` combines `StatBridgeRho`, `StatBridgeChiC`, `StatBridgeChiOne` (`StatBridgeChiOne.lean:141-217`, needing `[Algebra O A] [IsScalarTower O A M]`) with `blockRhoFull`/`blockRhoLat`, `StatBlockChiCFull`/`blockChiCLat`, `StatBlockChiOneFull`/`blockChiOneLat` (`CharacterColumnKernelsOfBlockChiCOfBlockChiOne.lean:103-238`). Printed `L13` put `E^2 = \delta E`, `e_1^2 = e_1`, and `k0 l g \in AE` in the shared preamble of `(a)–(c)`, whereas `(b)` does not assume `e_1^2 = e_1` and `(c)` assumes none of those three equations.

Broadened the subsection preamble paragraph before `L7`, `L7`, `L10`, and `L13` to reflect the exact module hypotheses and moved `e_1^2 = e_1` into `L13(a)` and `E^2 = \delta E`, `\kappa^0_l(g) \in AE` into `L13(a),(b)`.

### P11.S3.R09.L9 (first root `blockRhoAbs` omitted)

First root `Formalism.NG.StatBlockRhoAbs` (`Formalism/CharacterColumnKernels/StatBlockRhoCount.lean:9-31`):

```lean
def StatBlockRhoAbs : Prop :=
  ∀ (O : Type*) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (G : Type*) [Group G]
    (d : Type) [Fintype d] (ρM : Representation O G (d → KO O)) (H : Type*) [AddCommGroup H]
    [Module O H] (Ψ : H →ₗ[O] coZ1s ρM) (δ : O),
    (∀ h : H, ∀ v : d → KO O, (Ψ h : G → (d → KO O)) = coD0 ρM v → (δ * δ) • v = 0) → ...
    Module.length O (LinearMap.ker Ψ) ≤
      ∑ w ∈ cols, ((j w : ℕ∞) * (eO * (e' w : ℕ∞) + vδ) + h0 w) + (cols.card : ℕ∞) * N * vδ →
    Module.length O H ≤
      ∑ w ∈ what₂, lenRow w + ∑ w ∈ cols, ((j w : ℕ∞) * (eO * (e' w : ℕ∞) + vδ) + h0 w) + s +
        4 * N * ((cols.card : ℕ∞) + 1) * vδ
```

Printed `L9` stated only the intermediate `lenChain` + `selRelax` bound (`\len \mathsf H \le \len\ker\Psi + \len(\Psi(\mathsf H)\cap B^1) + s + \sum \beta_w`). Appended the `StatBlockRhoAbs` specialization (`M=(K/\cO)^{\mathsf n}`, coboundary condition, kernel bound, arbitrary finite index set) and its 2-line proof at the end of `L9`.

### P11.S3.R05 (fault (c): downstream first Lean root `theorem_n5_of_ring_inputs`, plus redundant `\pi\in Z` in `(b)`)

First root `Formalism.MainNotions.N.K.Final.theorem_n5_of_ring_inputs` (`Formalism/AdmissibleDesigns/StatementOneBChangedOfOpen.lean:271-293`): proves `TruncatedSeriesCountingIdentities.GlobalLatticeIndexTheorem` (`res:P11.S3.R14`) from ring inputs, calling `Norm.design_normalized_of_admitted` (which uses `\pi \in Z` to construct an `IdempotentChoiceData` via `adm51`) and `normalized_ring_data`. Once an `IdempotentChoiceData` is assumed in `R05(b)`, `Norm.design_normalized` (`DesignNormalizedOfAdmitted.lean:150-333`) needs no `\pi\in Z` hypothesis. Removed redundant `\pi\in Z` from `(b)` (keeping a parenthetical note pointing to `rem:P11.S3.R05.use`~(1)) and added a concluding sentence noting that the formalization combines `(a)–(d)` directly with the remaining family hypotheses of `res:P11.S3.R14`.

---

## 3. Convention, totality & `C.1` fixed-letter checks

- **`C.1` fixed letters (`x, \varepsilon, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j`)**:
  - `P11.S3.R03(d)`: fixed `t \mapsto \mathsf t` (`t = D.R.t` appears in `(a)` of the same lemma).
  - Remaining occurrences of `C.1` letters in `P11_S2_f.tex` (e.g. `b`-like/local conventions inherited from Section 2/Part XI notations `m, e`, dummy `x` in `R01(b)`, points `x \in X` in `R04` / `R06` / `R05`) are part of the established Part XI local notations.
- **Totality conventions**:
  - `P11_S3_a.tex` `Conventions`: added `$0\cdot\infty=\infty\cdot0:=0$` in $\overline\N$, matching `P11_S3_b.tex` line 5 and covering `WachTwistTheoremDeltaClause` ($\ell=0$ in $\cO$, $\mathsf t\le 1$) and empty zero-coefficient terms in `R09.L13`, `R09`.
  - `rem:P11.S3.R01.conv` covers `s(\rho)`, `\Sha`, and `\nu(\ell)` totality conventions.
  - `(P11.S3.R03(a))`: all `log` arguments (`Q_S`, `t`, `r`, `n`, `\ell` primes) are strictly positive integers, so `Real.log 0 = 0` is not triggered.
