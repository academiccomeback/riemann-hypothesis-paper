# Statement audit, batch P7_c

Files: `sections/P7_S5_b.tex` (unit `P7.S5.R05` with `D1`–`D2`, `L1`–`L14`), `sections/P7_S5_c.tex` (unit `P7.S5.R11` with `L1`–`L8`, `R1`, `P1`), `sections/P7_S5_d.tex` (unit `P7.S5.R13` with `D1`, `D1.rem`, `L1`–`L11`, `rem`).
Source of truth: the Lean archive (`lean-archive/lean/src`, read only), read via `rhq.py sig`/`src`/`file`.
Scope: all `\label{res:<id>}` items excluding `.ledger` / `.LG` remarks. For each item, the printed statement was compared against the first root of its `\Lean` line and the underlying Lean definitions, structures, and companion roots where a unit bundles multiple clauses.

Verdicts: `EXACT` (same statement as Lean, an instance/equivalent repackaging at the section's fixed setting, or a stronger form proved in the text — stated which), `DEVIATION` (differs from Lean but true as printed, or missing/imprecise local binder/notation), `WRONG` (false, ill-defined, or cites a non-existent item), `NOT CHECKED`.

Totals: **43** non-ledger labelled results (`17` in `P7_S5_b.tex`, `11` in `P7_S5_c.tex`, `15` in `P7_S5_d.tex`; excluding `1` ledger remark `P7.S5.R11.LG` in `P7_S5_c.tex` and `7` ledger remarks `L2.ledger`, `L3.ledger`, `L5.ledger`, `L7.ledger`, `L8.ledger`, `L9.ledger`, `R13.ledger` in `P7_S5_d.tex`).
- **EXACT**: `38`
- **DEVIATION**: `4` (`P7.S5.R05.L12`, `P7.S5.R05.L13`, `P7.S5.R11.L3`, `P7.S5.R13.L10`)
- **WRONG**: `1` (`P7.S5.R13`, due to `(CM-c)` citing non-existent `\cref{res:P7.S2.R10}~(c)`)
- **Statements corrected**: `5` (all `DEVIATION` and `WRONG` items)
- **Proofs needing repair (`needs_proof_repair`)**: `none` (every corrected statement remains completely proved by the existing proof text, or cross-references `P7.S5.R13.L3` for the parenthetical general-prime note in `P7.S5.R11.L3`).

Recompilation (`build_section.py ... --name <key>_audit`):
- `P7_S5_b_audit`: `OK`, `24` pages, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (`32` cross-file undefined references).
- `P7_S5_c_audit`: `OK`, `17` pages, `0` undefined control sequences, `0` multiply defined labels, `4` pre-existing overfull boxes > 10pt at lines 177–180, 277, 371–378, 590, max 26pt (`47` cross-file undefined references).
- `P7_S5_d_audit`: `OK`, `15` pages, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (`84` cross-file undefined references).

Backups of originals before edits: `paper/tex/build/scratch_audit_P7_c/orig/`.

## Summary Table

### `P7_S5_b.tex` (17 items)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P7.S5.R05.D1 | `Formalism.L2.Th1.F.wZeta` (+ `wSigma`, `wEta`, `area`, `s2`, `sgStar`, `herm`, `opU`, `semiChar`, `th0`, `thetaZeroCharacter`, `scalePair`, `cmTheta`, `cmPair`, `omegaK`, `HasCMBy`, `jInv`, `cmL`, `CmOK`, `H.opU`, `matH`, `dualLat`, `IsSelfDual`, `IsSemiChar`, `alphaQ`, `Th`, `blk4`, `pow4`, `tens4`, `stdH`, `stdLat`, `IsIsom`, `imgLat`, `relIdx`, `inter`, `F0`, `stdChar`, `kernel4`, `LocNorm`, `InMul`, `hOK`) | EXACT | Conventions (2) and (e) explicitly handle `relIdx = 0` when infinite and exclude `N_g = 0` from `K` | none |
| P7.S5.R05.D2 | `Formalism.L2.Th1.E.IntCurve` (+ `Unif`, `g₂`, `g₃`, `curveL`, `shortW`, `logSer`, `expSer`, `taylor0`, `taylorMv`, `inW`, `inU`, `Dinv`, `jet`, `phO`, `sigS`, `fLog`, `lU`, `phL`, `phW`, `phC`, `IntMv`, `Integral`, `JetsIntegral`, `JetsIn`, `jetPair`, `frameM`, `thetaLin`, `thetaZ`, `thetaProd`, `betaPair`, `IsPairFrame`, `IsEigenFrame`, `mapVec`, `MaximalUnramifiedExtension`, `EmbSep`) | EXACT | `(c)`/`rem:P7S5R05-D2` clarify `φ` against `phC`/`phW`; `(h)` matches `EmbSep` | none |
| P7.S5.R05.L1 | `GlobalTheory.ThLoc.place_extends_to_iso` (`LamExt`, `IotaExt`) | EXACT | — | none |
| P7.S5.R05.L2 | `GlobalTheory.ThLoc.GoodTwo.isPrincipal_pow_prime_over_two` (+ `PI.GoodTwo.Chain`, `TwoIsog`) | EXACT | `(b)` stands under "`d` squarefree" of `L2` (whereas `PI.GoodTwo.Chain` needs only `d % 8 = 7`; harmless restriction, matching the two uses with `d` prime) | none |
| P7.S5.R05.L3 | `GlobalTheory.ThLoc.goodOrdinaryModelAtTwo_cmLattice_seven_mod_eight` (`GoodModelTwo`) | EXACT | — | none |
| P7.S5.R05.L4 | `GlobalTheory.ThLoc.LocJets.data` (+ `cmPairHasCMBy`, `MulRing`, `IotaOK`, `half_notMem`, `conj_omegaK`) | EXACT | — | none |
| P7.S5.R05.L5 | `Formalism.L2.Th1.H.opUMul` (+ `opUIsom`, `opUBlk4`, `opUStd`, `interReps`, `ProductThetaMem`, `th0Basic`, `stdDataCm`) | EXACT | — | none |
| P7.S5.R05.L6 | `Formalism.L2.Th1.H.quadraticSemicharacter_identity_reformulated₂` (+ `tens_std`) | EXACT | — | none |
| P7.S5.R05.L7 | `Formalism.L2.Th1.GD.GramTransfer` (+ `gram_transfer`) | EXACT | — | none |
| P7.S5.R05.L8 | `Formalism.L2.Th1.GD.GramBasic` (+ `EigenCompat`, `EigenFrame`, `eigenSplit`, `InertiaRam`, `SepPairs`, `IntNorm`, `EigenFrameE`, `pair`) | EXACT | — | none |
| P7.S5.R05.L9 | `Formalism.L2.Th1.G.jets_in_norm_holds` (+ `jets_fourth_holds`, `jetAdditive`, `intOp`, `prodInt`) | EXACT | `(d)` matches `intOp` directly (no `‖2‖ = 1` assumption) | none |
| P7.S5.R05.L10 | `Formalism.L2.Th1.G.ShapeAt` (+ `ShapeOrth`, `KernelTwo`, `ShapeCong`) | EXACT | `(a)` stronger: omits `‖jet₂‖ ≤ ‖d‖^{-1/2}` (`ShapeOrth` assumes `ShapeAt`); proved in text | none |
| P7.S5.R05.L11 | `Formalism.L2.Th1.GD.JetsLinZ` (+ `JetsLin`, `ShapeLin`) | EXACT | `(b)` stronger: omits `‖2‖ = 1` (`JetsLin` assumes `‖(2 : K)‖ = 1`); proved in text from `L9` and `L10 (b)` | none |
| P7.S5.R05.L12 | `Formalism.L2.Th1.D.CurveNormEndomorphisms.cdata` (+ `endoDatum_of_model`, `IsEndoCurve`) | DEVIATION | Definition of a *CM endomorphism datum* omitted `$S$ finite` and `$P \mapsto P^-$ an involution of $S$` (`IsEndoCurve` requires `[Fintype ι]` and `∀ P, neg (neg P) = P`, used in `CurveJetsUnram`) | Added `$S$ finite, $P\mapsto P^-$ an involution of $S$,` to the definition sentence |
| P7.S5.R05.L13 | `Formalism.L2.Th1.G.CurveJetsUnram` (+ `JetsCM`, `jets_phW_three`, `ShapeCM`, `TransIntC`, `intS_exp_mul_translate`, `ThetaZeroTwoCM`) | DEVIATION | `(a')` second clause had `$d \equiv 7 \pmod 8$` instead of `$d \equiv 3 \pmod 4$` (`jets_phW_three` has `d % 4 = 3`, `d % 3 = 2`), omitted subscript `E^\iota_L`, and omitted `d > 0`; `(b)` omitted `d > 0` and "`p` is a prime"; `(c)` omitted "`prime`"; `(d)` omitted `s ∈ ℂ, N ≥ 1`; `(e)` omitted `d > 0`, `s ∈ ℂ, M ≥ 1` | Fixed `(a')` second clause to `$d \equiv 3 \pmod 4$ is a positive integer`, added subscript `E^\iota_L`, and restored `d > 0`, `p` prime, `s \in \C`, `N \ge 1`, `M \ge 1` across `(a')`–`(e)` |
| P7.S5.R05.L14 | `Formalism.L2.Th1.GD.TensStd` (+ `fourth_power_std`, `ThetaFourthTensorPowerProductShape`, `fourth_power_theta`) | EXACT | — | none |
| P7.S5.R05 | `GlobalTheory.T.normalisedThetaCMCurveTheorems_of_algebraicTranslates` (`Inputs`, `inputs_of_algT`) | EXACT | Conditional wrapper `AlgTAll → Inputs` explained in `rem:P7S5R05-statement`; auxiliary positivity (`a>0`, `d>0`, `λ≠0`) and unused `ω̄_d ω_0 / 2 ∉ L` in `(v)` noted there | none |

### `P7_S5_c.tex` (11 non-ledger items)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P7.S5.R11.L1 | `Formalism.MainNotions.DIV.Inh.orbit_admissible_of_split_bound` | EXACT | — | none |
| P7.S5.R11.L2 | `GlobalTheory.KerStd.exists_kur_frob_tauEmb_posPl` (+ `norm_tauEmb_posPl_conj_eq`) | EXACT | — | none |
| P7.S5.R11.L3 | `GlobalTheory.T.isStandardBasesLatticeAtPlace_of_adapted_bases` (`StdBases`, `BasR`) | DEVIATION | Printed lemma restricted to `p` of inert or signal class; Lean quantifies over all primes `(p : ℕ) [Fact p.Prime]` (`StdBases` includes `(p = D.host.d → DualB D P)`) | Appended parenthetical noting full Lean prime generality and cross-reference to `res:P7.S5.R13.L3` |
| P7.S5.R11.L4 | `GlobalTheory.T.standardSeries_scaled_eq_orthonormalSeries_hyperbolicSubst` (`IsHypPair`) | EXACT | — | none |
| P7.S5.R11.L5 | `GlobalTheory.T.exists_of_inertPrimeEllipticCurveLocalData` (`BeData`, `BeStd`) | EXACT | — | none |
| P7.S5.R11.L6 | `GlobalTheory.T.orbitIdentity_all_of_integralClass_hostLog_alt` (`HostLog`) | EXACT | — | none |
| P7.S5.R11.L7 | `GlobalTheory.T.normalisedFamily_standardBases_integrality_alt` (`HostAt`) | EXACT | — | none |
| P7.S5.R11.L8 | `GlobalTheory.Ggeo.KerComb.comb_of_tied` | EXACT | Uses `(Hyp*)` (consequence of `(Hyp)` via `P7.S5.R11.LG (v)`) and derives algebraicity via `P6.S2.R03` + `(Alg)` rather than assuming `AlgTAll` | none |
| P7.S5.R11 | `GlobalTheory.T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius` (`EvenConditionsInert`, `BeFam`) | EXACT | Printed under `(Hyp*)` with `(Hyp)` equivalence stated in text/`R11.R1(d)`; omits `Even (N_j N_{j+1})` (automatic since `k` even, `t` odd) | none |
| P7.S5.R11.R1 | (remark — no `\Lean` line) | EXACT | — | none |
| P7.S5.R11.P1 | `GlobalTheory.KerStd.HostInert.hostAt_inert` (`GenusOneModelExistsLattice`, `CurveDict`, `IntInert`) | EXACT | — | none |

### `P7_S5_d.tex` (15 non-ledger items)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P7.S5.R13.D1 | `GlobalTheory.Pdv.At` (+ `UnUnit`, `EvenConditionsAtC`, `EvenConditionsAllReal`, `HasThetaProductForm`, `BHyp`, `JetIntegralityBis`, `KvalGe`, `ThetaKernelShapeAtD`, `ShapeD`, `LevelFree`, `ofKer`) | EXACT | Omits automatic parity `Even (N_i N_{i+1})` (explicitly explained in `(0)`); `(a)` matches `HasThetaProductForm`/`ShapeS`/`logS`/`beS`/`BHyp` | none |
| P7.S5.R13.D1.rem | (remark — no `\Lean` line) | EXACT | — | none |
| P7.S5.R13.L1 | `Formalism.MainNotions.DIV.Inh.orbit_admissible_of_split_bound` | EXACT | — | none |
| P7.S5.R13.L2 | `GlobalTheory.Ggeo.KerComb.comb_of_tied` | EXACT | — | none |
| P7.S5.R13.L3 | `GlobalTheory.T.isStandardBasesLatticeAtPlace_of_adapted_bases` | EXACT | — | none |
| P7.S5.R13.L4 | `Formalism.L2.Ker.KerEntTied.Adapted` (`AdaptedTh`, `stdSer`) | EXACT | — | none |
| P7.S5.R13.L5 | `GlobalTheory.T.thetaExpansionRealPlaces_stdSer_of_adm'` (`lattice_pairs_odd_degree_isometric`) | EXACT | — | none |
| P7.S5.R13.L6 | `GlobalTheory.T.frobeniusConjugation_conditions_adaptedKernelDatum` | EXACT | — | none |
| P7.S5.R13.L7 | `GlobalTheory.T.jetIntegralityBis_ofKer_of_hyp` | EXACT | — | none |
| P7.S5.R13.L8 | `GlobalTheory.T.kernelDatum_thetaSeries_shape_at_d_adaptedBases` | EXACT | — | none |
| P7.S5.R13.L9 | `GlobalTheory.T.kernelEntries_hyp_of_columnSideProperties` (`ColSide`, `TopPinned`) | EXACT | — | none |
| P7.S5.R13.L10 | `GlobalTheory.T.conditions_at_standardKernelComparison_trueColumns` (`Duty`, `FormsPin`, `KerEntTied.RK`, `nuT`, `jetC`) | DEVIATION | (1) Unquantified/unbound `u`, `μ` in `(c)` and free `u` in `(d)`; (2) undefined notation `\nu^T_{u,i}(\tau,r)` in `(c)` and its proof (Lean `nuT D u i τ r = ⌊nuRow D u (i+1) τ r⌋₊ = \mathrm{jo}_i(\tau)_r`); (3) called `jet_{\mathfrak m}` a "Taylor coefficient ... normalised by the generators", whereas `jetC cD G m` has no division by `\mathfrak m!` | Quantified `every word u, every used label \mu` in `(c)` and `(d)`; replaced `\sum_r \nu^T_{u,i}(\tau,r)` with `\sum_{r=1}^{N_i}\mathrm{jo}_i(\tau)_r` (`P6.S2.R05` for `u`); rewrote `jet_{\mathfrak m}` clause via `J_{s,\Theta_i(c,c')}(\mathfrak m)=s^{\mathfrak m}\partial^{\mathfrak m}\Theta_i(c,c')(0)` of `P6.S2.R03 (g)` |
| P7.S5.R13.L11 | `GlobalTheory.T.kernelPairScalars_isUnit_trueColumns` (`KFTie.UnIs`, `MtType`) | EXACT | — | none |
| P7.S5.R13 | `GlobalTheory.PdvClose.at_of_true_columns` (`At`, `ColNorm`, `ColIn.JetsIn`, `StdKer`) | WRONG | `(CM-c)` cited `\cref{res:P7.S2.R10}~(c)`, which does not exist (`P7.S2.R10` has only `(a)` and `(b)`; `CurveDict` is in `res:P7.S2.R10.ledger`, item `(1)`) | Replaced `\cref{res:P7.S2.R10}~(c)` with `the curve dictionary recorded in the ledger remark of \cref{res:P7.S2.R10}, item~(1) \textup{(}\cref{res:P7.S5.R11.P1}~\textup{(}b\textup{)}\textup{)}` |
| P7.S5.R13.rem | (remark — no `\Lean` line) | EXACT | — | none |

---

## Details: DEVIATION and WRONG

### `P7.S5.R05.L12` (`P7_S5_b.tex`, DEVIATION)

Lean definitions (`CurveEndoAll.lean:22-28`, `SecondLogDerivativeUnique.lean:136-148`, `StatementV.lean:34-43`):
```lean
def IsEndoCurve (W : WeierstrassCurve K) {ι : Type} [Fintype ι] (neg : ι → ι) (xP yP : ι → K)
    (al : K) : Prop :=
  (∀ P, W.toAffine.Equation (xP P) (yP P)) ∧ (∀ P, neg (neg P) = P) ∧
  (∀ P, xP (neg P) = xP P ∧ yP (neg P) = W.toAffine.negY (xP P) (yP P)) ∧
  PowerSeries.C (al ^ 2) * PowerSeries.rescale al (wpReg W) =
    wpReg W + ∑ P, (wTr W (xP P) (yP P) - PowerSeries.C (xP P + W.b₂ / 12))
```
Before the edit (`P7_S5_b.tex:357`), the definition of a *CM endomorphism datum* required only:
"A tuple $(W,S,P\mapsto P^-,(x_P,y_P),\alpha_p,\bar\alpha_p,s)$ over a field $\mathbb K$ satisfying the three displayed identities of (b) ..., with $(x_P,y_P)\in W(\mathbb K)$ and $(x_{P^-},y_{P^-})=-(x_P,y_P)$".
Without `$S$ finite` and `$P\mapsto P^-$ an involution of $S$`, the finite sum $\sum_{P\in S}$ and the identity $(P^-)^-=P$ needed by `IsEndoCurve` (and used via `P7.S5.R08` in `L13`) were missing from the abstract definition (while already present in (a)).

Correction: inserted `$S$ finite, $P\mapsto P^-$ an involution of $S$,` into line 357 of `P7_S5_b.tex`. The printed proof of `L12` constructs $(S, P\mapsto P^-)$ in (a) with $S$ finite and $(P^-)^-=P$, so no proof change is needed.

---

### `P7.S5.R05.L13` (`P7_S5_b.tex`, DEVIATION)

Lean statements:
- `Formalism.L2.Th1.G.CurveJetsUnram` (`StatementV.lean:34-43`)
- `Formalism.L2.Th1.Top.JetsCM` (`GoodModelAll.lean:47-51`): `∀ (dK : ℕ) (L : PeriodPair), dK % 4 = 3 → HasCMBy dK L → ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ¬ p ∣ dK → ...`
- `GlobalTheory.ThLoc.jets_phW_three` (`IntSExpMulTranslate.lean:75-78`):
```lean
theorem jets_phW_three (d : ℕ) (L : PeriodPair) (hmod : d % 4 = 3) (h3 : d % 3 = 2) (hCM : HasCMBy d L)
    (ι : ℂ ≃+* ℂ_[3]) (W : WeierstrassCurve ℂ_[3]) (hU : Unif 3 L ι W) (hW : IntCurve W)
    (i : ℕ) (hi : 1 ≤ i) : ‖C.jet (logSer W) (E.phW 3 L ι W) i‖ ≤ 1
```
- `Formalism.L2.Th1.Top.ShapeCM` (`GoodModelAll.lean:42-46`): `∀ (dK : ℕ) (L : PeriodPair), dK % 4 = 3 → HasCMBy dK L → ∀ (p : ℕ) [Fact p.Prime], p ∣ dK → ...`
- `GlobalTheory.ThLoc.intS_exp_mul_translate` (`IntSExpMulTranslate.lean:136-140`): `(p : ℕ) [Fact p.Prime] (hp2 : p ≠ 2) ... (s : ℂ) (N : ℕ) (hN : 0 < N) (hlN : ¬ p ∣ N) (hNs : (N : ℂ) * s ∈ L.lattice)`
- `Formalism.L2.Th1.B.ThetaZeroTwoCM` (`StatementL.lean:34-43`): `∀ (d : ℕ) (L : PeriodPair), d % 8 = 7 → ... ∀ (s : ℂ) (M : ℕ), 0 < M → ¬ 2 ∣ M → (M : ℂ) * s ∈ L.lattice → ...`

What differed (`P7_S5_b.tex:375-379`):
1. In `(a')`, the second clause printed `d ≡ 7 (mod 8), d ≡ 2 (mod 3)`, whereas `jets_phW_three` requires only `d % 4 = 3` and `d % 3 = 2` (restricted range; the printed proof of `(a')` already uses only `d ≡ 3 (mod 4)` and `3 ∣ d + 1`), and wrote `D^i\varphi_{E^\iota_L,L}(0)` without the curve subscript `E^\iota_L`.
2. Because Lean quantifies over `(d : ℕ)` / `(dK : ℕ)` with `d % 4 = 3` or `d % 8 = 7`, `d > 0` holds in Lean (`HasCMBy` and `omegaK d` require `d > 0` for `K = Q(\sqrt{-d})`), whereas `(a')`, `(b)`, `(e)` omitted `is a positive integer` (allowing negative integers such as `-1`).
3. `(b)` omitted `is a prime` on `p | d`; `(c)` omitted `prime` on `p`; `(d)` omitted `s ∈ C, N ≥ 1`; `(e)` omitted `s ∈ C, M ≥ 1` (Lean has `0 < N` and `0 < M`; without positivity, `M = -1` or `N = 0` would sneak in, and `s` was undeclared in `(d)`, `(e)`).

Correction (`P7_S5_b.tex:375-379`):
- In `(a')`: changed `d ≡ 3 (mod 4)` → `d ≡ 3 (mod 4) is a positive integer`, `D^i` → `D_{E^\iota_L}^i`, and `if d ≡ 7 (mod 8), d ≡ 2 (mod 3)` → `if d ≡ 3 (mod 4) is a positive integer with d ≡ 2 (mod 3)`.
- In `(b)`: added `is a positive integer` and `p is a prime with p ∣ d`.
- In `(c)`: `Let p be odd` → `Let p be an odd prime`.
- In `(d)`: `If Ns ∈ L with 3 ∤ N` → `If s ∈ C, N ≥ 1, 3 ∤ N and Ns ∈ L`.
- In `(e)`: added `be a positive integer`, completed parallel verb structure (`L have CM by O_K, W be an integral curve...`), and changed `If Ms ∈ L with M odd` → `If s ∈ C, M ≥ 1 is odd and Ms ∈ L`.
Proof is unaffected (`(a')` proof already proves `d ≡ 3 (mod 4), d ≡ 2 (mod 3)`).

---

### `P7.S5.R11.L3` (`P7_S5_c.tex`, DEVIATION)

Lean statement (`IsStandardBasesLatticeAtPlaceOfAdaptedBasesStatement.lean:7-9` and `StdBases.lean:12-18`):
```lean
theorem _root_.GlobalTheory.T.isStandardBasesLatticeAtPlace_of_adapted_bases :
  ∀ (D : D7) (p : ℕ) [Fact p.Prime] (lam : Qbar →+* ℂ_[p]) (N : ℕ)
    (L : Submodule (𝓞 D.host.E) (Fin N → D.host.E))
    (P : D.what₂.Tau → Matrix (Fin N) (Fin N) D.host.E),
    L.FG → (∀ τ, GL3Columns.BasR D lam τ L ((P τ).map (tauEmb D lam τ))) →
    (∀ τ τ', Formalism.L2.Ker.ConjPr lam τ τ' → P τ' = Formalism.L2.Ker.dualM (P τ)) →
    StdBases D lam L P
```
where `StdBases` (`StdBases.lean:12-18`) is:
```lean
def StdBases ... : Prop :=
  (∀ τ, LocBasisW D (tauEmb D lam τ) L (P τ)) ∧
  ((IsResidueClassZero D p ∨ IsSg D p) → ∀ z : Bool × HH D,
    ((P (tauPl D (posPl D p z 1))).map D.host.conj).transpose * P (tauPl D z) = 1) ∧
  (p = D.host.d → DualB D P)
```
What differed: `P7.S5.R11.L3` is stated under `"Let p be of inert or signal class"` because `(C3)` in `P7_S5_c.tex` defines `"system of standard bases"` only for inert or signal primes (omitting the ramified duality clause `(S3)` at `p = d`). Thus `R11.L3` was a restricted form of the first Lean root; the general `∀ p` statement with `(S3)` is proved in `res:P7.S5.R13.L3` (`P7_S5_d.tex:74-80`).

Correction (`P7_S5_c.tex:214`): appended `\textup{(}In the formalization the result holds for every prime $p$ once the ramified duality condition at $p=d$ is included in the definition of a system of standard bases; for inert and signal primes that condition is void, and the general case is proved in \cref{res:P7.S5.R13.L3}.\textup{)}`.

---

### `P7.S5.R13.L10` (`P7_S5_d.tex`, DEVIATION)

Lean root and definitions:
- `GlobalTheory.T.conditions_at_standardKernelComparison_trueColumns` (`ConditionsAtStandardKernelComparisonTrueColumnsStatement.lean:13-15`) returns `GlobalTheory.Pdv.Duty t`.
- `GlobalTheory.Pdv.Duty` (`IsEntC.lean:39-44`): `col : ColSide t`, `entC : IsEntC t`, `rk : t.RK`, `forms : ∃ t', ColSide t' ∧ FormsPin t'`.
- `Formalism.L2.Ker.KerEntTied.RK` (`JetFieldLeKR.lean:179-184`):
```lean
def KerEntTied.RK ... (t : KerEntTied ex) : Prop :=
  ∀ u μ, Formalism.BasicNotions.DV.Used D μ → ∀ i, i < D.R.m →
    ∀ (c : (D.chTw u μ).cls i) (c' : (D.chTw u μ).cls (i + 1))
      (m : DVar D.what₂.Tau (D.R.N i) (D.R.N (i + 1)) →₀ ℕ),
    (∀ τ, degAt m τ = ∑ r, nuT D u i τ r) →
    ∃ k : D.what₂.LL, D.what₂.embLL k = ((D.chTw u μ).rhoDet i c * (D.chTw u μ).rhoDet' i c') * jetC (t.O u μ).dgen ((t.O u μ).Th i c c') m
```
- `GlobalTheory.KerJ.FormsPin` (`FormsPin.lean:37-39`): `∀ u μ, DV.Used D μ → ∃ G, FormsAre (ex.tw.fm u μ) (t.O u μ) G ∧ StabPin t u μ G`.
- `Formalism.L2.Ker.nuT` (`FirstKernelLawReading.lean:249-250`) and `GlobalTheory.KerWt.nu_t_identity` (`ThetaDistributionUnfolded.lean:1053-1065`): `nuT D u i τ r = ⌊DV.nuRow D u (i + 1) τ r⌋₊ = DV.nuRow D u (i + 1) τ r` (`r : Fin (D.R.N i)`), which in the paper's notation (`P6.S2.R05` / `P7.S1.R01`) is `\mathrm{jo}_i(\tau)_r` for `u` and `1 ≤ r ≤ N_i`.
- `Formalism.L2.Ker.jetC` (`ThDistC.lean:56-61`): `jetC cD G m = (m.prod fun k n => cD k.1 ^ n) * derivAt0 G m` (unnormalised partial derivative multiplied by generator powers `s^{\mathfrak m}\partial^{\mathfrak m}G(0)` = `J_{s,G}(\mathfrak m)` of `P6.S2.R03 (g)`, NOT divided by `\mathfrak m!` like `\operatorname{tay}_{\mathfrak m}`).

Three defects in the original `P7.S5.R13.L10`:
1. Unquantified/free binders: `(c)` said `"at every used label, i < m, c, c'"` without naming or quantifying `u` or `\mu`, even though `O(u,\mu)`, `\rho_i(c)`, `\Theta_i(c,c')` depend on both `u` and `\mu`; `(d)` said `"for every used label \mu, the standard stabiliser datum of (u,\mu)..."` leaving `u` free.
2. Undefined object (fault (e)): `\sum_r \nu^T_{u,i}(\tau,r)` in `(c)` (and its proof) did not exist anywhere else in the paper.
3. Conflicting/wrong description of `\operatorname{jet}_{\mathfrak m}`: `"where \operatorname{jet}_{\mathfrak m} is the Taylor coefficient of \cref{res:P6.S2.R03} normalised by the generators of the lift object"` contradicted `P6_S2.tex` (`\operatorname{tay}_{\mathfrak m}` divides by `\mathfrak m!`, whereas `J_{s,\Theta}(\mathfrak m) = s^{\mathfrak m}\partial^{\mathfrak m}\Theta(0)` does not).

Correction (`P7_S5_d.tex:180, 184`):
- Added `at every word u, every used label \mu` in `(c)` and `for every word u and every used label \mu` in `(d)`.
- Replaced `\sum_r \nu^T_{u,i}(\tau,r)` in both `(c)` and its proof by `\sum_{r=1}^{N_i}\mathrm{jo}_i(\tau)_r` with `\textup{(}\mathrm{jo}_i` the jet order of `\cref{res:P6.S2.R05}` for `$u\textup{)}`.
- Replaced the `\operatorname{jet}_{\mathfrak m}` clause with: `where \operatorname{jet}_{\mathfrak m}(\Theta_i(c,c'))=J_{s,\Theta_i(c,c')}(\mathfrak m)=s^{\mathfrak m}\partial^{\mathfrak m}\Theta_i(c,c')(0) is the jet of \cref{res:P6.S2.R03}~\textup{(}g\textup{)} formed with the generators s=c_D of the lift object O(u,\mu)`.

---

### `P7.S5.R13` (`P7_S5_d.tex`, WRONG)

Lean statement (`AtOfTrueColumns.lean:30-48`):
```lean
theorem at_of_true_columns :
  Formalism.L2.KerInert.AlgTAll →
  Formalism.L2.KerInert.GenusOneModelExistsLattice →
  Formalism.L2.KerInert.Rep.CurveDict →
  Formalism.L2.KerInert.IntInert → ... → GlobalTheory.Pdv.At ex t.ent
```
In `P7_S5_d.tex:204`, hypothesis `(CM-c)` read:
`\item the curve dictionary of \cref{res:P7.S2.R10}~(c);`
However, `\cref{res:P7.S2.R10}` in `P7_S2.tex:325-334` has only items `(a)` and `(b)`; `P7_S2.tex:338` explicitly notes that the curve dictionary `"is not established in this paper; its statement is recorded in \cref{res:P7.S2.R10.ledger}, item (1)"`, which is also how `P7.S5.R11.P1 (b)` (`P7_S5_c.tex:633`) cites it.

Correction (`P7_S5_d.tex:204`): changed `(CM-c)` to:
`\item the curve dictionary recorded in the ledger remark of \cref{res:P7.S2.R10}, item~(1) \textup{(}\cref{res:P7.S5.R11.P1}~\textup{(}b\textup{)}\textup{)};`
The proof (`P7_S5_d.tex:225`) invokes `(CM-c)` solely via `P7.S5.R11.P1`, so no proof repair is needed.

---

## Details: stronger forms, instances, and totality conventions

- **`P7.S5.R05` wrapper (`rem:P7S5R05-statement`)**: `normalisedThetaCMCurveTheorems_of_algebraicTranslates : AlgTAll → GlobalTheory.ThLoc.Inputs` bundles `jInt` (i), `modelTwo` (ii), `jetsOdd` (iii), `jetsTwo` (iv), `jetsThree` (v), `EmbSep → ShapeEigenLoc` (vi), `algT` (`AlgTAll`), and `lamExt` (vii). Its Lean proof uses `AlgTAll` only to fill field `Inputs.algT`; `P7_S5_b.tex` prints the 7 content statements `(i)`–`(vii)` and records the conditional wrapper in `rem:P7S5R05-statement`.
- **Stronger forms proved in print**:
  - `P7.S5.R05.L10 (a)`: drops the hypothesis `‖jet₂‖ ≤ ‖d‖^{-1/2}` contained in `ShapeAt` (`ShapeOrth` assumes `ShapeAt`, `StatementS.lean:44`); proved directly in print (`L10 (a)` proof).
  - `P7.S5.R05.L11 (b)`: drops `‖2‖ = 1` present in `JetsLin` (`StatementA.lean:54`); proved from `L9` and `L10 (b)` without `|2| = 1`.
  - `P7.S5.R11` and `P7.S5.R11.L8`: work from `(Hyp*)` (`(Hyp) ⇒ (Hyp*)` in `P7.S5.R11.LG (v)`), and `L8` obtains coefficient algebraicity from `(Alg)` + `P6.S2.R03` without `AlgTAll`.
  - `P7.S5.R11` and `P7.S5.R13.D1`: omit the Lean parity hypothesis `Even (D.R.N i * D.R.N (i + 1))` in `EvenConditionsInert`, `EvenConditionsAtC`, and `JetIntegralityBis` (`OrbitPlaces.lean:307, 311, 313, 341`), proved from `k` even and `t` odd (`Ranks.k_even`, `Ranks.t_odd`).
- **Lean totality conventions handled explicitly**:
  - `relIdx = 0` when infinite (`IsSemiChar.lean:63-64`): Conventions `(2)` of `P7_S5_b.tex` states the convention explicitly, and `R05.D1 (e)/(f)` and `L6`/`L7` require `N_g ≠ 0`, `N'_g ≠ 0`, `p ∤ N_g`.
  - `lamC lam x = 0` for `x ∉ Qbar` (`C2` of `P7_S5_c.tex`): explicitly declared and unused because `(Alg)` guarantees algebraicity of all Taylor coefficients evaluated by `λ_w`.
  - `nuT = ⌊nuRow⌋₊`: `GlobalTheory.KerWt.nu_t_identity` proves `nuRow D u (i+1) τ r` is a positive integer on `r : Fin (N_i)`.
  - `ColNorm` (`ColNorm.lean:15`) writes `j ≤ B.R.m - 2 + 1`; since `2 ≤ B.R.m` (`Ranks.two_le_m`), this equals `j ≤ m - 1` as printed in `(H1)` of `P7.S5.R13` and `L9`.
  - `(H2)` of `P7.S5.R13` (`ColIn.JetsIn` + `JetsRatDeg`) matches `trueKernelJets_mul_detCharacters_mem_coefficientField` (`(A.chiF)⁻¹` vs `I.rho * I.rho'`) and multi-index block degree `\sum_r \mathrm{jo}_i(\tau)_r` (`P6.S2.R05`).
  - `P7.S5.R13.D1 (a)`: verified line-by-line against `EvenConditionsAllReal` → `HasThetaProductForm` (`ColDefs.lean:34-39`), `ShapeS`, `logS` (`pos y.1 (2 * (i - 1))` = `z^{(-2e)}`), `beS`, and `BHyp` (`Statement.lean:85-94`).

## Non-affecting notes

- Lean proof bodies were not audited beyond the checks needed for stronger forms and the corrected statements (`(a')` proof of `L13`; `L10 (a)`, `L11 (b)` proofs; `(c)` proof of `R13.L10`; `R13` proof).
- In `P7.S5.R05 (v)`, the printed statement keeps `\bar\omega_d\omega_0/2 \notin L` from `ThetaZJetsThree` (`ThetaZJetsThree.lean:29`), and `rem:P7S5R05-statement (3)` notes it is not used (`\omega_0/2 \notin L` suffices).
- In `P7.S5.R05.L4` and `L6`–`L8`, the formalization passes explicit `(h_ok : Mat...)` / `Unif` arguments bundled into the printed standing assumptions (`W` models `L`, `(a,b,c,d)` CM quadruple, `θ ∈ Th(...)`), matching Lean.
