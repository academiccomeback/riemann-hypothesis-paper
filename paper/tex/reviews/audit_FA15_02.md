# Statement audit FA15_02 (Appendix A.9 to A.12)

Files: `sections/P15_S9.tex`, `sections/P15_S10.tex`, `sections/P15_S11.tex`, `sections/P15_S12.tex`.
Scope: the 37 results listed in the batch. Each was compared with the **first** Lean root on its `\Lean` line (`rhq.py sig/src`), with the predicates and structures of that root unfolded as far as stated below. Clauses of an omnibus result that belong to *later* roots were not audited unless noted; where a structure was not unfolded this is said.

Summary: 23 EXACT, 5 DEVIATION, 7 WRONG, 2 NOT CHECKED. 12 statements corrected; 2 Ledger remarks added (A.9.6, A.12.6). All three changed files recompile with 0 undefined control sequences (`P15_S9_audit`, `P15_S10_audit`, `P15_S12_audit`). `P15_S11.tex` was not changed.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| A.9.1 | `GlobalTheory.Published.Principalisation` | WRONG | (b) said "a smooth blow-up sequence ... gives ...", which reads as *every* sequence; Lean is existential | "a" changed to "some" |
| A.9.2 | `PositivityTheory.FormalThickening.formalAlgebraisation` (= `Published.FormalAlgebraisation`) | DEVIATION | (c): $\psi_l$ was an iso $Y_l\to X_{S_l}$ but used in $\psi_{l+1}\circ\beta_l=\psi_l$ and $\psi_l^*\mathcal M$ (needs maps to $X$) | $\psi_l\colon Y_l\to X$ inducing $Y_l\cong X_{S_l}$ |
| A.9.3 | `GlobalTheory.KVFromPair.kawamataViehweg_of_nadelVanishingPair` (concl. `Published.KawamataViehweg`) | EXACT | (b) matches (IsNef, IsBig, CanonLB unfolded) | none |
| A.9.4 | `PositivityTheory.Tls2.Pl.poincareLelong` (= `ArithmeticPoincareLelongFormula`) | DEVIATION | (a) assumed "conjugation-invariant"; Lean `IsSmoothHerm` is smoothness only | hypothesis removed |
| A.9.5 | `...ArakelovDirectHeights.arCalc_direct` (concl. `Published.ArCalc`) | WRONG | (a)(iii) summed only over **horizontal** components of div(s); Lean `ArMix` sums over all codim-1 points (vertical ones contribute $(L\vert_Z)^D\log p$) | sum over all prime divisors, horizontal and vertical |
| A.9.6 | `PositivityTheory.Pf1.HilbertSamuelMoriwaki.hsChain` | WRONG | (c)(iii) "small-generation" left undefined and dropped the Lean hypothesis $\deg(A^D\cdot X_\Q)>0$ (`IsSmallGeneratedDatum.deg_pos`); fibre-nefness was imposed on all of (c), but `G7.Statement` and `ArithmeticHilbertSamuelUpperBound` do not assume it | small-generation spelled out with $\deg>0$; fibre-nef moved into (i), (ii); Ledger added |
| A.9.7 | `GlobalTheory.dualAbelianScheme` (= `Published.DualAbelianScheme`) | EXACT | (a)(ii) matches (`AbDual.IsDual` unfolded) | none |
| A.9.8 | `GlobalTheory.Published.ToroidalCharts` | EXACT | the clause of (c) carried by the root (smooth compactification, SNC boundary, complete étale charts with periods from $M'$-level forms) matches; `Model`, `Moduli`, `SAB`, `PELUnif` not unfolded | none |
| A.9.9 | `GlobalTheory.UPel.HT.model_nonempty` | WRONG | (a) dropped the datum hypothesis `Datum.dom` (complex structure $J$ on $\Lambda\otimes\R$, positivity, signature trace condition) and distinctness of the $\tau_i$ | hypothesis added |
| A.9.10 | `GlobalTheory.GoodMetric.goodChernWeil` | WRONG | $X$ (and $Y$) are `ProjVar.Var`: smooth and geometrically integral; the paper said only "projective" | "smooth geometrically integral" added for $X$ and $Y$ |
| A.9.11 | `UpperTheory.Lit.farguesExact` | EXACT | (b) matches | none |
| A.9.12 | `GlobalTheory.Nef.semiAbelianLieSeminegative` | EXACT | matches | none |
| A.9.13 | `...Ar.Sl.slopeBound_and_lemmaS_of_siegel` (concl. `SlopeBoundSt`) | EXACT | matches; hypothesis `LineOfLargeDegree` is A.9.6(d), used in the proof | none |
| A.9.14 | `GlobalTheory.CompanionTheory.Ar.PB.Inputs` | DEVIATION | (a)(iii) claimed integrability of $-\log\Vert v\Vert$ for *reduced SNC* div(v); Lean `UnifIntStatement` has `IsSNC A L' v ![1] ![Dg]`: one smooth component of multiplicity 1 | restricted to one smooth reduced divisor |
| A.10.1 | `UpperTheory.Et.etale_finiteness_of_duality` (= `EtC.E4`) | EXACT | finiteness clause of (a) matches | none |
| A.10.2 | `UpperTheory.Gal.LocalSmoothExtension.HolomorphicLefschetzFormula` | EXACT | matches (`W1.IsTan` unfolded) | none |
| A.10.3 | `CrystallineSemistableComparison.CstSmooth` | DEVIATION | (a) claimed isomorphisms, $\dim V^s=\dim H^s_{dR}=\dim D^s_{cris}$ and compatibility with $B_{cris}\hookrightarrow B_{dR}$; Lean gives injective, filtered, strict ($B_{dR}$) and $\varphi$-equivariant injective ($B_{cris}$) comparison maps and crystallinity | (a) restated with injective maps; dimension equalities and compatibility removed |
| A.10.4 | `GlobalTheory.Published.DeRhamPotSemistable` | EXACT | matches (`IsPst` = rank over $\Q_\ell^{nr}$, the paper's "equivalently" form) | none |
| A.10.5 | `GlobalTheory.Cong.ClosedAtL` | EXACT | (b) matches (`LinApprox` unfolded) | none |
| A.10.6 | `GlobalTheory.Published.BhattScholzeIntegral` | EXACT | (a)(i) for $L=\Q_\ell$ and (a)(ii) match; general $L$ is from a later root; `Realises` not unfolded | none |
| A.10.7 | `GlobalTheory.MemLoc.ax_sen_tate` | EXACT (stronger form) | Lean gives $\C_\ell^H\subseteq\overline{(\Qlbar)^H}$; the reverse inclusion is immediate from continuity of the action | none |
| A.10.8 | `GlobalTheory.Published.FontaineBcris` | EXACT | the seven `Core` properties match the first sentence of (a) | none |
| A.11.1 | `ReciprocityTheory.Gal.LocalFiniteness` | EXACT | matches (`LocalFinitenessAt` unfolded; $r=0$ case trivially true) | none |
| A.11.3 | `UpperTheory.V.Published.FerreroWashington` | EXACT | matches | none |
| A.11.4 | `UpperTheory.V.ML.sysOfLax` | EXACT | (a) matches (`Lax`, `Sys`, `AdmP`, `Over`, `nrm` unfolded; "$q\nmid p_0$" is implied in Lean by `orderOf 0 = 0`) | none |
| A.11.5 | `PositivityTheory.KB.bStarOdd` | EXACT | (a) matches (`zSeq`, `psi`, `lev` unfolded) | none |
| A.11.7 | `UpperTheory.V.Published.BorelInjC` | EXACT | matches (`levelRep`, `cohDim` unfolded) | none |
| A.12.1 | `GlobalTheory.Published.ArthurClozelStrongTC` | EXACT | matches (`IsNormChar`, `SelfTw`, `GalCut.IsLift` unfolded) | none |
| A.12.2 | `PositivityTheory.Rg.BcN.BaseChangeIsobaricN` | EXACT | (a) matches (`IsBaseChangeN`, `CsdAsc` unfolded) | none |
| A.12.3 | `GlobalTheory.JR.UnitMatch` | DEVIATION | (a) wrote $\vert E^\times\vert_E=\vert F^\times\vert_F$ without saying $\vert\cdot\vert_E$ extends $\vert\cdot\vert_F$; with the normalised absolute value of $E$ this fails for every unramified quadratic $E/F$ | normalisation and non-triviality of $*$ stated |
| A.12.4 | `GlobalTheory.Published.ClozelCohomological` | EXACT | "regular algebraic $\Rightarrow$ cohomological" matches (`IsRegAlg` unfolded) | none |
| A.12.5 | none (comparison entry) | NOT CHECKED | no Lean declaration | none |
| A.12.6 | `GlobalTheory.Published.LocalLanglandsGL` | WRONG | the $\GL_{\mathsf t}$ law in Lean (`Laws.det`) is for $\chi\circ\det$, not the generalised Steinberg; $\mathrm{Art}_w$ and $\mathcal E_w$ are existential inside `IsRec`, not fixed beforehand | law and quantifiers corrected; Ledger added |
| A.12.7 | `UpperTheory.V.Z.Bc.QuadBC2` | EXACT | (a) matches | none |
| A.12.8 | `UpperTheory.V.W.ModUAlt` | NOT CHECKED | `ModularAlt` bundle (`RingProps`, `Dense`, `PointTheoremBaseObject`, purity/classicality density, `TwistOk`) not unfolded; only `P1core`, `P3core` read | none |
| A.12.9 | `UpperTheory.V.Published.HilbertEisOne` | WRONG | (a) Fourier coefficient: Lean's `chiI` gives $0$ for divisors $\mathfrak r$ sharing a prime with $\mathfrak c$; the printed product over unramified $w$ gave $1$ for them | sum restricted to $(\mathfrak r,\mathfrak c)=1$ |
| A.12.10 | `GlobalTheory.Published.JacquetShalikaRigidity` | EXACT | (a) matches | none |

## Details (Lean evidence)

### A.9.1 (WRONG, corrected)
`Published.Principalisation`: `∃ (Y' : Scheme) (s : Y' ⟶ Y), IsIntegral Y' ∧ SmoothOfRelativeDimension d (s ≫ f) ∧ IsProjOver (s ≫ f) ∧ IsSmoothBlowupSeq f I.support s ∧ IsIso (s ∣_ I.support.compl) ∧ EffCartier (I.comap s) ∧ Snc (vanishingIdeal (I.comap s).support)`. Existential in the blow-up sequence; read universally, the printed (b) is false. (`IsSmoothBlowupSeq`, `FinalTheorems.Snc`, `EffCartier`, `Blowup` unfolded: centres smooth over $\Bbbk$ and over $Z$; SNC = locally a product of part of a regular system of parameters.)

### A.9.2 (DEVIATION, corrected)
`FormalAlgebraisation.Schemes` returns `b : ∀ e, (Y e).left ⟶ X.left` with `IsPullback (b e) (Y e).hom X.hom (thick R I e)`, `β e ≫ b (e+1) = b e`, `LBIso (N e) (M.pull (b e))`. The printed $\psi_l$ was an isomorphism onto $X_{S_l}$, which makes $\psi_{l+1}\circ\beta_l=\psi_l$ ill-typed.

### A.9.4 (DEVIATION, corrected)
`ArithmeticPoincareLelongFormula` hypotheses: `IsArithVar P (n+2)`, `IsSmoothHerm (L j)`, `IsSmoothHerm A`, `IsSmoothHerm B`, `B.a = 0`, `IsSectionOn P A s`. `IsSmoothHerm A := ContDiffOn ℝ ⊤ A.h {...}`; `HermLine` has no conjugation field. The printed "conjugation-invariant" was an extra hypothesis (statement weaker, still true). Dimensions: `IsArithVar P d` means Krull dim $=d+\vert K\vert$, so `n+2` = rel. dim $D+1$ with $n=D$, as printed.

### A.9.5 (WRONG, corrected)
`ArMix`: `Φ (X none * (Σ n_i X_i)^D) = ∑ᶠ z, ((M.div hr).mult z : ℝ) * h z - (comb L n).archInt M D hr`, where `h` is the arithmetic height (`IsArithHeight`, whose `vertical` field gives $h(Z)=(L\vert_Z)^d\log\#\kappa$ for vertical $Z$) and `mult` is the Cartier multiplicity at every codimension-one point (`mult_divOfSec`, coheight 1). Vertical components are included; the printed restriction to horizontal $Z$ made the formula false in general. `logNorm = log|r| - φ/2` is $\log\Vert s\Vert$ (not squared), so the archimedean term as printed is right. Uniqueness of $h_{\bar L}$ is `IsArithHeight.unique` (archive), not in the root but proved.

### A.9.6 (WRONG, corrected; needs proof repair)
`G7.Statement`: `1 ≤ D → IsIntersectionSystem II → IsArithVar (mCoordIdeal y) (D+1) → Birational y → IsSmallGeneratedDatum P0 y D A → IsConjInvariantH A → limsup ... ≤ II ...` with `[CharZero Ω]`; `IsSmallGeneratedDatum` = `P0 ≤ mCoordIdeal y`, `IsSemipositiveRel`, `deg_pos : 0 < genDeg (mCoordIdeal y) D A.a`, and generation of $\mathcal O(\mathsf a)$ on every chart by finitely many small elements of `chartLat y A.a 1`. No `NefOnFibres`. `ArithmeticHilbertSamuelUpperBound`: `A.a = a` with `a : K → ℕ`, `MonomialsBounded`, semipositive, conj.-invariant, no `NefOnFibres`. `ArithmeticVolumeBig`/`MoriwakiBigCurve`/`ArithKleiman` do assume `NefOnFibres`. Lattices: `chartLat` (algebraic) for vol_alg, `chartLatNm` (integral closure) for vol_lat, as printed. Remaining differences not changed: `ArithKleiman` needs no birational generic point (the printed setting assumes one: weaker, true).
Ledger: the printed proof cites literature for fibre-nef bundles; (c)(iii) without fibre-nefness is proved in Part IX (`P9.S2.R21`, `P9.S2.R22`).

### A.9.9 (WRONG, corrected)
`UPel.HT.Datum` field `dom : ∃ J, J∘J = -1 ∧ EF(Jx,Jy)=EF(x,y) ∧ (x≠0 → 0 < EF(Jx,x)) ∧ (J commutes with O) ∧ trace condition` with `S = m(∑ τ_i(c) + n ∑_{τ(ω)=conj ρc} τ(c) − ∑ conj τ_i(c))`, `tr_ℝ A_c = 2 Re S`, `tr_ℝ(J A_c) = −2 Im S`; `tau : Fin a ↪ (F →+* ℂ)` (distinct). These were missing. Other fields checked: `split`, `disc_p`, `rankO`, `splitP`, `perfP` ($p$-prime discriminant), `Base` (`unit`, `comax`, `apart`), `Model` (quasi-projective, smooth of rel. dim $\mathsf a(\mathsf n-1)$, representing). `central` follows from `splitP`.

### A.9.10 (WRONG, corrected)
`GoodChernNumbers`/`FlagPushForward` quantify over `X Y : ProjVar.Var F`; `Var` has `smooth : SmoothOfRelativeDimension dim ...` and `geomIntegral`. The printed "X/F projective" dropped both. `rootDiscr`, `antisymm`, `fibrePoint`, `HasChernIntegral`, `IsGood` unfolded and match the printed $\Delta$, antisymm and integral. Note (not changed): the printed (a) identifies the value with "the Chern number"; Lean gives it as the flag intersection number $(\mathrm{chRoots}(R)\cdot\mathrm{fibrePoint}\cdot Y)$.

### A.9.14 (DEVIATION, corrected)
`UnifIntStatement`: `IsSNC A L' v ![1] ![Dg]` and `IsSNC A (L+L') (s·v) (Fin.snoc m 1) (Fin.snoc W Dg)`; `AnForm.M.IsSNC` makes each `W k` locally a single coordinate hyperplane. So div(v) is one smooth divisor of multiplicity one. `RegGlobalStatement` (with `IsRegFamily`, `IsRegFamilyC2`, `IsSingWeight`, `IsGradBound`, `IsAdaptedAtlas`), `ConvergenceStatement`, `ConvergenceSignedStatement`, `ConvergenceRateStatement`, `PullbackStatement` match (a)(i)–(iii). Not changed: the printed "$C\ge1$" is not in Lean (`∃ C t₀`) but follows by shrinking $\tau_0\le e^{-e}$ (all clauses are then monotone in $C$). NOT CHECKED: (b) (no matching conjunct identified among the roots) and the eleven other conjuncts of `PB.Inputs`, which this unit does not state.

### A.10.3 (DEVIATION, corrected)
`CstSmooth = SmoothModelCrystalline ∧ DeRhamComparisonSmooth ∧ CrysPhi`. `ComparisonOn` gives a pairing `c : V^n →+ (Dual_K(H_dR) →+ B_dR)` with `fin` (finite dims, `Fil^{n+1}=0`), `equi`, `inj` (images of a basis $B_{dR}$-independent), `fil`, `strict`, `nat`; `CrysCmp` gives an injective, $G_K$- and $\varphi$-equivariant natural pairing into `C.C`. No surjectivity, no dimension equality, no compatibility between the two maps. `HTBij` (later root) gives $\dim V^n=\sum_a\dim H^{n-a}(\Omega^a)$, kept in (b). Not unfolded: `Res`, `perC` (identified with $B_{cris}$, $D_{cris}$ as the paper does). The stronger printed form is the classical Faltings–Tsuji theorem, so it was true; it was not what the root proves. Downstream: `P10.S4.R06`(a)(i)–(ii) restates the stronger form and reduces to A.10.3(a); that unit should be audited against the same roots.

### A.12.3 (DEVIATION, corrected)
`JR.Unram`: `finrank_eq : finrank F E = 2`, `star_fix`, `star_ne`, `norm_star`, `unram : ∀ y : E, ∃ x : F, ‖y‖ = ‖x‖`, where `‖·‖` on `E` is the `NormedAlgebra` norm extending that of `F`. With the normalised absolute value of $E$, $\vert E^\times\vert_E=q^{2\Z}\ne q^{\Z}$. The rest of (a) matches (`act`, `actU`, `inv`, `HasInv`, `sec`, `companion`, `hankel`, `Delta`, `lastDet`, `eta` with $\eta(0)=1$, `Meas`, `unitG`, `unitU`, `MatchAt`).

### A.12.6 (WRONG, corrected; needs proof repair)
`IsRec h rc := ∃ (a : Weil h →* (E_w)ˣ) (ha : IsLocalArtin h a) (ε : EpsFamily A), IsDeligneEps ε ∧ Laws a ha ε rc`, and the root states `∃! rc, IsRec h rc`. So the Artin map and $\varepsilon$-family are existential with $\rec_w$, not fixed first. `Laws.det : rc (cls (IrrRep.det (Fin t) χ hχ)) = sumList (... (rc χ).lpTw ((t−1)/2 − j))`, and `IrrRep.det n χ := IrrRep.ofChar (detChar n χ)` is the character $\chi\circ\det$. A generalised Steinberg representation corresponds to a parameter with non-zero monodromy (`Laws.langlands` uses `WD.lpSp`), so the printed law was false. Other laws checked: `bij`, `dim`, `one`, `eps` (for cuspidal $\pi$), `twist`, `central`, `dual`, `cusp` (iff), `langlands`, `prod`, `supp`, `sph`, `sat` ($\alpha_i^{-1}$), `depth`; `FieldCompatible`.
Ledger: the comparison paragraph in the proof speaks of "the $\GL_{\mathsf t}$ generalised Steinberg law"; it must be rechecked against the corrected law.

### A.12.9 (WRONG, corrected)
`HilbertEisOne`: coefficient `∑ᶠ 𝔯 ∈ {𝔯 | 𝔯 ∣ 𝔪}, chiI ω c 𝔯` with `chiI ω c I = ∏ᶠ w, (if c w = 0 then ω(ϖ_w) else 0) ^ ordI w I`. A divisor with a prime of the conductor gets $0$ (and $0^0=1$ elsewhere). The printed $\prod_{w:\mathfrak c(w)=0}$ gave such divisors the value $1$: for $\mathfrak m=\fp_w$ with $\mathfrak c(w)\ne0$ the printed coefficient was $2$, Lean's is $1$.

### Results judged EXACT: notes
- A.9.8: root unfolded to `HasChart`, `Tor.Datum`, `Tor.Level`, `Tor.Coeff`; `Model`, `Moduli`, `SAB`, `PELUnif`, `levelForms`, `IsMonomial` summarised, not unfolded. Fan, ampleness and log-KS clauses are from later roots (not audited).
- A.10.6: `Realises`, `FCrys` not unfolded.
- A.10.7: Lean states one inclusion; equality is immediate.
- A.11.4: `AdmP` has no "$q\nmid p_0$"; it is forced by `¬ l ∣ orderOf (r : ZMod q)` since `orderOf 0 = 0`. The printed explicit condition is equivalent.
- A.12.2: `IsDiscrete` of `V i` not unfolded.

## NOT CHECKED
- A.12.5: no Lean declaration (comparison with Theorem G).
- A.12.8: `UniversalOrdinaryDeterminantRing.ModularAlt` / `HidaPropsAlt` not unfolded beyond `P1core`, `P3core`.
- Clauses of omnibus results belonging to later roots (for example A.9.1(a), A.9.2(a),(b),(d),(e), A.9.3(a),(c)–(e), A.9.4(b),(c), A.9.6(a),(b),(d), A.9.14(b), A.10.1(b)–(f), A.11.4(b), A.12.4(b),(c)) were not audited in this batch.
