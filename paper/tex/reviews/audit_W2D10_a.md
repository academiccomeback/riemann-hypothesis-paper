# Statement audit W2D10_a

Lean archive: `E:/Riemann Hypothesis/lean-archive/lean/src` (read only). 14 results audited, none left unchecked.

Totals: EXACT 9, DEVIATION 2, WRONG 3. Statements corrected: 5. Proofs needing repair: 2 (Ledger remarks added).

All four edited files recompile with 0 undefined control sequences and 0 multiply defined labels:
P10_S4_a_audit, P11_S4_b_audit, P11_S5_c_audit, P11_S2_b_audit.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| res:P10.S4.R01 | `UpperTheory.Gal.G3.vFin_holds` (with `GlobalTheory.GalV.VFin/VCont/VInv/VBc/VGal`, `EtC.E1`--`E8`) | DEVIATION | (b) the splitting-cover identity was written with the composite $\sigma_j\circ t_{g,\Omega}$, which is ill-typed ($\sigma_j\colon W\to(Y_g)_\Omega$, $t_{g,\Omega}\colon(Y_g)_\Omega\to Z_\Omega$); (e) proper base change was stated without saying that $X\to\operatorname{Spec}A$ is proper and $\ell\in A^\times$ | (b) now $c^*\circ T=\sum_j(t_{g,\Omega}\circ\sigma_j)^*$; (e) now states the properness of $X\to\operatorname{Spec}A$, $\ell\in A^\times$ and the isomorphism to the special fibre |
| res:P10.S4.R06 | `UpperTheory.Gal.Seam.HT.htSpecGood` (with `UpperTheory.Gal.Seam.cstSmooth`) | WRONG | (a)(i) asserted equal dimensions of $V^s$, $H^s_{\mathrm{dR}}$, $D^s_{\mathrm{cris}}$ and (a)(ii) asserted comparison isomorphisms; the formalization (`CstSmooth`) supplies only finite-dimensionality, $\operatorname{Fil}^{s+1}=0$, and injective, equivariant, filtration-strict maps | (a)(i) now: finite-dimensional crystalline (hence de Rham) $V^s$, finite-dimensional $H^s_{\mathrm{dR}}$, $D^s_{\mathrm{cris}}$, $\operatorname{Fil}^{s+1}H^s_{\mathrm{dR}}=0$; (a)(ii) now: injective $B_{\mathrm{dR}}$- and $B_{\mathrm{cris}}$-linear comparison maps with the stated compatibilities. The proof (citing the classical inputs) remains valid |
| res:P10.S8.R08.L1 | `UpperTheory.TP.Tools_k` (with `tools_holds_k`, `HgtFst_k`) | EXACT | none | none |
| res:P10.S8.R10a | `UpperTheory.BaseChangeIdentities.definiteN_of` (with `GlobalTheory.Published.BaseChangeIsobaricTransfer`) | EXACT | none | none |
| res:P11.S2.R07.L16 | `Formalism.MainNotions.N.Ln03.Pf.coordSteps_holds` (with `finalArc_holds`) | WRONG | the hypothesis "$D_{\mathrm{cris}}(V)=D_{\mathrm{dR}}(V)$ with matching filtrations" omitted the clause of `DdREqDcris` that every $\tau$-part of $D_{\mathrm{dR}}(V)$ is finite-dimensional of dimension $\dim_{\LL}V$ | clause added to the hypothesis. L16's own proof is unaffected (it only uses the hypothesis) |
| res:P11.S2.R07.L17 | `Formalism.ExponentWindows.E.JumpSetWindowBounds.primArc` (with `Prim.arcHyp`) | EXACT | none | none |
| res:P11.S2.R07.L19 | `GlobalTheory.T.fontaine_fullFaithful_exact_psi` | EXACT | the extra claim that $A$ is free over $\varphi(A)$ is true and argued in the proof | none |
| res:P11.S2.R07.L12 | `GlobalTheory.T.localLifting_theoremE_hypotheses_admitted` (with `GlobalTheory.AdmThmE.admitted_all`) | EXACT (statement) | the statement matches; the proof supplies L16's corrected hypothesis through L18(ii), which as printed lacks the $\tau$-dimension clause | Ledger remark `res:P11.S2.R07.L12.ledger` added after the proof |
| res:P11.S2.R17.L6 | `GlobalTheory.T.weight_good_reduction_at_prime` (with `LocalSituation.TBeAt`) | EXACT | Lean proves a stronger form (`tbe_all`, unconditional in the twist) | none |
| res:P11.S4.R10.L1 | `Formalism.BasicNotions.NTw` (with `NExp`, `NTw.NonzeroIndexPlace`) | EXACT | none | none |
| res:P11.S4.R10 | `GlobalTheory.ExportClose.exportAt_of_bundles_alt` (with `GlobalTheory.Mem.Top.ExportAt`) | EXACT | none | none |
| res:P11.S4.R05.D1 | `Formalism.BasicNotions.NChTie` (with `NChoice`, `TwGoodAt`, `TwGoodOne`) | EXACT | none | none |
| res:P11.S4.R04.D1 | `Formalism.MainNotions.N.KillingConditions.HubData` (with `DataAD`) | DEVIATION | the set-up left the length and error-bound components of the hub data free at inert and split $\ell_i$; the formalization's `DataAD` pins them down (`len0I`, `error_bound_inert_eq`, `eS`, `len0S`, `error_bound_split_eq`) | (d) now says these components are the ones prescribed by the formalization, gives the inert length ($\mathrm{len}_i(v)$), and notes they are not used in this Part |
| res:P11.S5.R07.L5 | `GlobalTheory.Pass.cutBound_of_steps_alt` | WRONG | the hypothesis asked (G1)--(G4) of R04.D1(h) "for every local index and every family $\mathbf r$"; (G3) of R04.D1(h) is a condition on a triple and is not meaningful for an arbitrary family. Lean's hypothesis is `GaloisFamilyConditions'`: `At.G1`, `GalS.G2a`, `GalS.G3` (= `G3a` and `ResidualCharpolyIndependent`), `At.G4` for every $(i,\mathbf r)$ | hypothesis rewritten with (G1), (G4), (G5), (G6), (G2a) of R07b.D2(c) and a new explicit (G3$'$); Ledger remark `res:P11.S5.R07.L5.ledger2` added |

## Details for DEVIATION and WRONG results

### res:P10.S4.R01 (DEVIATION)

- (b) In the printed definition of a splitting cover, $\sigma_j\colon W\to(Y_g)_\Omega$ are sections of $s_{g,\Omega}$ and $t_{g,\Omega}\colon(Y_g)_\Omega\to Z_\Omega$ is the other leg of the correspondence. Only $t_{g,\Omega}\circ\sigma_j\colon W\to Z_\Omega$ is defined, and it is the map whose pullback lands in $H^*(W)$, as $c^*\circ T$ requires. The printed $\sigma_j\circ t_{g,\Omega}$ is a notational slip. `VGal` assumes `∃ T, IsCorrOp l (H.sΩ Ω g) (H.tΩ Ω g) T`, and `GlobalTheory.GalV.IsCorrOp` requires `pullTot l (sch.map c) (T x) = ∑ j, pullTot l (sch.map (σ j ≫ t)) x`; `σ j ≫ t` is diagrammatic composition, i.e. $t\circ\sigma_j$.
- (e) Proper base change holds for proper morphisms with $\ell$ invertible; the printed item did not say so. The corrected text states it, matching the classical input in `EtC`.
- Notes (no change): `VCont`, `VBc` and `VGal` are Props carried as classical inputs, not proved in the archive; the statement is labelled as classical inputs, so this is consistent. Lean's `piece` is a generalized eigenspace; the claim that Galois preserves it follows from commutation with $T$ in either reading.

### res:P10.S4.R06 (WRONG, corrected)

`UpperTheory.Gal.Seam.cstSmooth : CrystallineSemistableComparison.CstSmooth`, and

```
def CstSmooth : Prop := SmoothModelCrystalline ∧ DeRhamComparisonSmooth ∧ CrysPhi
```

`DeRhamComparisonSmooth` gives `Nonempty (ComparisonOn Model.Sm)`, whose fields are `fin` (V and H_dR finite-dimensional, `∀ x ∈ FilR M.q n (n + 1), x = 0`), `equi`, `inj` (linear independence over B_dR of the images of a Q_l-basis, i.e. injectivity of the B_dR-linear extension), `fil`, `strict`, `nat`. `CrysPhi` gives `Nonempty (CrysCmp ...)` with `fin`, `equi`, `inj`, `phi`, `nat`. Nothing asserts surjectivity or equality of dimensions. The printed (a)(i)-(ii) claimed comparison isomorphisms and $\dim V^s=\dim H^s_{\mathrm{dR}}=\dim D^s_{\mathrm{cris}}$, which the formalization does not use or prove, so the statement was not what Lean proves. Corrected to the injective forms; the later uses (via `htSpecGood`) need only these.

### res:P11.S4.R04.D1 (DEVIATION, corrected)

`Formalism.MainNotions.N.KillingConditions.DataAD` (CommutingEndomorphismCondition.lean:167-179) constrains the hub data:

```
len0I : ∀ i, InertK D (D.nd.l i) → ∀ π lam, X.len0 i π lam = (X.lenRow i lam : ℝ)
error_bound_inert_eq : ∀ i, InertK D (D.nd.l i) → ∀ π, X.errorBoundHub i π = ...
eS / len0S / error_bound_split_eq : (split case formulas)
```

The printed set-up listed these components without these constraints. Since they are not used in this Part, the correction records that they are the prescribed ones and gives the inert length explicitly.

### res:P11.S5.R07.L5 (WRONG, corrected, proof repair needed)

`GlobalTheory.Pass.cutBound_of_steps_alt` takes `GaloisFamilyConditions' (D := D)`:

```
def GaloisFamilyConditions' : Prop :=
  ∀ i r, GoodR D.nd i r →
    At.G1 D.nd i r ∧ UpperTheory.GalS.G2a D.nd D.naut i r ∧ UpperTheory.GalS.G3 D.nd i r ∧ At.G4 D.nd i r
def G3 (i) (r) : Prop := G3a N i r ∧ ResidualCharpolyIndependent N i r
def G3a (i) (r) : Prop :=
  ((N.l i ≠ H.g 0 ∧ N.l i ≠ H.g 1) ∨ GlobalTheory.CoefDuty.Live N i) → DistinctAbsIrredConstituents N i r
```

and also `admG5`, `admG6`, `tie0`. The printed hypothesis "(G1)--(G4) of R04.D1(h)" for every index and family refers, for (G3), to a condition that depends on a triple, so it was ill-formed. The corrected hypothesis spells out (G3$'$) (the content of `G3a` and `ResidualCharpolyIndependent`) and (G2a) of R07b.D2(c). The proof's appeal to step (15) of `res:P11.S5.R07.steps` must be read with these conditions; the Ledger remark records this.

### res:P11.S2.R07.L16 (WRONG, corrected)

`Formalism.MainNotions.TruncatedSeriesCountingBounds.DdREqDcris` (CrystallineMapLemmas.lean:156-167):

```
(Dcris PD ρ).map (ιV PD) = DdR PD ρ ∧
∀ τ : K →ₐ[Qp] LL, FiniteDimensional LL ↥(DdRE PD ρ τ) ∧
  finrank LL ↥(DdRE PD ρ τ) = finrank LL V ∧
  ∀ a : ℤ, FildR PD ρ τ a = (FilCris PD ρ a ⊓ DcrisL PD ρ (...)).map (ιV PD)
```

The printed hypothesis kept the bijectivity and the filtration identification but dropped the middle clause (each $\tau$-part of $D_{\mathrm{dR}}(V)$ finite-dimensional of dimension $\dim_{\LL}V$). It is now included. L16's proof only consumes the hypothesis, so it is unaffected.

### res:P11.S2.R07.L12 (EXACT statement, proof repair needed)

L12's proof supplies L16's hypothesis by L18(ii). The formalization proves the full `DdREqDcris` (`GlobalTheory.Per.DdREqDcris.record_caseA`, via `map_Dcris_eq_DdR`), but L18(ii) as printed states only the bijectivity and filtrations, not the $\tau$-dimension clause now required by L16. Ledger remark `res:P11.S2.R07.L12.ledger` added.

## Out-of-scope observations (not edited)

- res:P11.S2.R07.L18 (ii) lacks the $\tau$-dimension clause of `DdREqDcris`, which `record_caseA` proves. Correcting it there would close the L12 Ledger.
- res:P11.S2.R07.L10 (W7): "jumps additive" corresponds in Lean to a union of jump sets; worth checking in that file's audit.
