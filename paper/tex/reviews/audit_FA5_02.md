# Statement audit FA5_02 — P5_S3.tex (20 results)

Scope: the 20 results named in the batch, as they stood in `paper/tex/sections/P5_S3.tex` on 2 Dec 2026.
Method: for each result the printed statement was compared with the first Lean root of its `\Lean` line
(`rhq.py sig/src`), unfolding the definitions and structures it uses (listed under each row in the details).
Recompiled: `build_section.py ... --name P5_S3_audit` — OK, 0 undefined control sequences, 0 multiply defined
labels, 0 overfull boxes > 10pt; 16 undefined references (other files, expected).

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P5.S3.R01 | `Formalism.HermitianLatticesTheory.mass` | WRONG (edge case) | (1) mass defined whenever a finite set R of class representatives exists, and declared "positive"; for non-definite h with finite R the stabilisers are infinite, so 1/\|U(h,L')\| is undefined and positivity fails (Lean: `Nat.card` of an infinite group is 0, term contributes 0; no finite R gives mass 0). (2) Parenthetical said L_F and R(M) at M∈{0,1} come from "the convention returning 1 on non-convergent products"; at M=0 every Lean factor is 0 (x/0=0, 0^{-1/2}=0), so the value is not produced by that convention. | Definition restricted to finite R with finite stabilisers; independence of R justified by conjugate stabilisers; positivity only for totally positive definite h (R08a); Lean conventions stated. Parenthetical on M∈{0,1} rewritten to name the conventions without asserting values. |
| P5.S3.R01.L1 | `...L3.QuadraticExtensionConjugation.differentIdeal_eq_top` | DEVIATION | Last clause printed L_(p) = ∩_{P\|pO_K} L_(P); the Lean root `locF_eq_loc` gives L_(p) = L_(P) for each maximal P above p, for every O_K-submodule. | Clause replaced by L_(p)=L_(P) for each P \| pO_K (also for submodules), "in particular" the intersection. Proof already proves this. |
| P5.S3.R03 | `GlobalTheory.Mass.binary_hermitian_represents` (`HermRepUnram`) | EXACT | — | — |
| P5.S3.R04 | `...L3.tendsto_ballCount` | EXACT | — | — |
| P5.S3.R05.D1 | `...L3.CongrP` (+ `vF`, `nkCount`, `akCount`, `alphaN`, `alphaL`, `alphaStd`, `vd`, `lamP`, `lamG`, `LIOrb.nu`, `repRatio`, `VecSplit`, `fibLoc`, `IsLocReps`, `psiP`) | WRONG (ill-defined points) | (1) α_p(h,L,α) defined as a limit for all α∈O_F; Lean `alphaN` is `limUnder` (junk value when no limit), and at α=0 the limit need not exist (e.g. M=1, p inert: ratio alternates 1, 1/N p). (2) λ(h,L)=∏_p λ_p(h,L) was defined for every L of the setting, including L=Λ_(p); for a prime q≠p, A_s(h,Λ_(p),q)=0 (the quotient is 0 but h(Λ_(p),Λ_(p)) has q-denominators), so α_q=0 and λ_q is a division by 0; the product index also reused the letter p of the fixed prime. | (1) "whenever these limits exist; they exist for α_p(h,L) and for α≠0 (R05.L1 (i)); for α=0 need not exist (formalization: unspecified value); statements here use only α≠0". (2) λ(h,L)=∏_{𝔮} λ_𝔮(h,L) stated for an integral O_K-lattice L, index renamed 𝔮. |
| P5.S3.R05.L1 | `...L3.local_density_ratio_holds` (`LocalDensityRatio`) | EXACT | — (explicit thresholds 2v+2v(α)+2 and 2v+1 confirmed: `alphaN_eq_of_le`, `firstFamilyOperatorEnd.alphaL_eq`) | — |
| P5.S3.R05.L2 | `...L3.exists_locReps` | DEVIATION | Lemma preamble imposed h(w0,w0)=α∈O_F∖{0} on both parts; the root `exists_locReps` (part (i)) holds for every splitting. | Hypothesis moved into (ii) (where `LIRatio` needs it). Ledger remark added after the proof: the proof of (i) still uses α. |
| P5.S3.R05.L3 | `...L3.U3.alphaL_eq` | EXACT | — | — |
| P5.S3.R05.L4 | `...L3.liPin` (`LIPin`) | EXACT | — | — |
| P5.S3.R05 | `...L3.liStat` (`LIStat`) | EXACT | — | — |
| P5.S3.R06 | `...L3.Step.repMass_eq` | EXACT | — (hypotheses `HermRepUnram`, `LIStat` are proved theorems; `MassConst` = the printed assumption on c) | — |
| P5.S3.R07 | `...L3.tendsto_singS_sum` | EXACT | — (Lean limit uses `lValEtaF`, equal to L_F(M,η^M) for M≥2 by R01.L1) | — |
| P5.S3.R08 | `...L3.massConst_succ` | EXACT (stronger form) | (i) prints the closed form = `massConst_all`; it implies the first root (MassConst(m−1,c) pins c via an orthonormal lattice, λ=1). | — |
| P5.S3.R09 | `Formalism.MainNotions.StandardLattice.massIdentity_holds` | EXACT (stronger form) | First root is the bound for the host field of a point D7; paper states it for every unramified CM K (= `LogLValueZetaBound` / `LogLFunctionEulerBound`, proved). | — |
| P5.S3.R13 | `GlobalTheory.DefiniteOrthonormal.landherrHasse` | EXACT (stronger form) | First root for D.host.E; general versions `exists_orthonormal`, `DefiniteMass.mass_eq_std` exist for any IsCMUnram E. | — |
| P5.S3.R14 | `Formalism.MainNotions.StandardLattice.IsVolMeas` (+ `VolTie`, `CDHaar`, `OmegaDensity`, `IsOmegaLeb`, `HA`, `HFinIn`, `latHat`, `finMat`, `infMat`) | EXACT | — (paper's normalisation is w.r.t. chosen frames; Lean's `IsVolMeas` quantifies over all frames — equivalent by R14.L1) | — |
| P5.S3.R14.L1 | `GlobalTheory.VolIndepClosed.volIndep` (`VolIndep` = `LatticeIndep ∧ IsometryTransport ∧ VolEqOfIsometric`) | DEVIATION | Printed only that the number vol(W) is independent of frames and L0, and isometry invariance of vol; the root says the normalised measure itself is the same for every unimodular L0 (`LatticeIndep`) and that an isometry carrying lattices transports the adelic group, rational points, normalised measures and fundamental domains (`IsometryTransport`). | Both clauses added to the statement; the printed proof already proves them. |
| P5.S3.R15 | `...GenusMassVolumes.mass_volume_identity_of_class_decomp` | EXACT (general E) | — | — |
| P5.S3.R16 | `GlobalTheory.VolRatioFromSiegelWeil.volumeRatio` | EXACT (general E) | — (Lean hypothesis `SiegelWeilUnitaryConvergent` is cited as A.5.4 and is also a Lean theorem) | — |
| P5.S3.R17 | `GlobalTheory.Glob.vol_eq_massI_all_sig` | EXACT (general E) | — | — |

Totals: 15 EXACT, 3 DEVIATION, 2 WRONG; 5 statements corrected; 1 result needs proof repair (R05.L2); 0 NOT CHECKED.

Caveat on R15, R16, R17 (and R14): the Lean statements are about the host field D.host.E of a point `D : D7`,
the Haar family `D.cd` and the volume `D.vol` tied by the hypothesis `VolTie D`; the paper states them for any
unramified CM field E with a fixed family c_{P,Q} and vol(W) := μ(F) (blueprint C.1.1 and C.5.4 make this the intended
reading). The printed proofs use only that E is unramified CM; I did not re-verify that the Lean proofs use nothing more.

## Details (Lean evidence for every DEVIATION and WRONG)

### P5.S3.R01 — WRONG (edge case), corrected

`Formalism.HermitianLatticesTheory.mass` (StatementMass.lean:11):
```
exact if hs : ∃ s, IsClassReps h L s then
  ∑ M ∈ hs.choose, ((Nat.card (autL h M) : ℕ) : ℝ)⁻¹ else 0
```
`autL h M = {g ∈ isom h | gmap g M = M}`; `IsClassReps` = finite set in the genus with a unique isometry-class
representative for each genus member. `Nat.card` of an infinite set is 0 and `0⁻¹ = 0`. The printed definition applied
whenever a finite R exists and asserted positivity via R08a, which (P5_S2_a.tex:303) is proved only for totally
positive definite h; for indefinite h (finite class number, infinite arithmetic stabilisers) the printed 1/|U(h,L')| is
undefined and the Lean value is 0, not positive.

Parenthetical: `eulerFac K 0 P` is `(1 - 1*1)⁻¹ = 0` (inert) or `(1-1)^(-1/2) = 0` (split, `Real.zero_rpow`), so
`lValEta K 0` is the limit 0 of a convergent product, not "1 for a non-convergent product". Rewritten without
claiming values.

### P5.S3.R01.L1 — DEVIATION, corrected

`Formalism.HermitianLattices.Ext.L3.locF_eq_loc` (IsUnimodularAtIffVd.lean:14):
```
theorem locF_eq_loc (hK : IsCMUnram K) (hF : IsFixF K F) {P : Ideal (𝓞 K)} (hP : P.IsMaximal)
    (L : Submodule (𝓞 K) V) :
    locF (P.comap (algebraMap (𝓞 F) (𝓞 K))) L = loc (K := K) P L
```
i.e. L_(P∩O_F) = L_(P) for each maximal P and every submodule; the printed intersection statement was weaker.
The other clauses agree with `differentIdeal_eq_top`, `natAbs_discr`, `discr_pos`, `isTotallyReal`, `discrTower`
(`|disc K| = disc F^2`, `[F:Q] = fDeg K`, `disc F = (2v)^f`), `lValEta_eq_lValEtaF` (M ≥ 2; `etaF` = −1 iff pO_K
prime).

### P5.S3.R05.D1 — WRONG (ill-defined points), corrected

`alphaN h L 𝔭 n := limUnder atTop (fun k => nkCount h L 𝔭 k n / N𝔭^(k*(2*finrank-1)))` and
`alphaL := limUnder atTop (akCount/N𝔭^(k*finrank^2))` (LocalDensityRatio.lean:51–58). `limUnder` returns an
arbitrary value when there is no limit. Stabilisation is proved only for n ≠ 0 (`alphaN_eq_of_le`, hypothesis
`hn : n ≠ 0`) and for `alphaL` (`firstFamilyOperatorEnd.alphaL_eq`, threshold `2*vd+1`). At n = 0, M = 1, p inert
and L unimodular, the normalised count is 1 for even k and 1/N p for odd k.

`lamP h L 𝔭 := alphaStd K 𝔭 M * N𝔭^(M*vd) / alphaL h L 𝔭`, `lamG F h L := ∏' 𝔭, lamP h L 𝔭`. For L = Λ_(p) and a
prime q ≠ p, q^k contains an element of O_F∖p, so the quotient L/(qO_K)^k L is 0 and `akCount` is 1 only if
h(x',y') ≡ 0 mod q^k for all x', y' ∈ L, which fails when h(Λ_(p),Λ_(p)) has denominators at q; then
`alphaL = 0` and the printed λ_q is a division by 0. All uses of λ(h,·) (R06, R08) are at integral lattices, which is
what the corrected statement says. Remaining clauses checked against `CongrP`, `vF`, `vd`, `nkCount`, `akCount`,
`alphaStd`, `LIOrb.nu`, `repRatio`, `VecSplit` (x0, injective isometric ι, h(x0,x0) ≠ 0, orthogonality, cover:
equivalent to the printed w0 ≠ 0, im ι = w0^⊥ since h is definite), `VecSplit.cut` (comap ι), `fibLoc`,
`IsIntegralAt` (values in locF 𝔭 O_K), `IsLocReps`, `psiP` (0 when no system exists): all agree.

### P5.S3.R05.L2 — DEVIATION, corrected; needs proof repair

`exists_locReps` (ExistsGlobalOfFibLocNeZero.lean:19):
```
theorem exists_locReps (hK) (hF) (hs : h.IsSymm) (hd : IsTotPosDef h) (S : VecSplit h h')
    {L} (hL : IsLattice K L) (hLi : IsIntegralLat h L) {𝔭} (h𝔭 : 𝔭.IsMaximal) : ∃ s, IsLocReps S L 𝔭 s
```
No hypothesis on h(x0,x0). Part (ii) = `LIRatio` (SigmaCount.lean:36), which does need `n ≠ 0` and
`h S.x₀ S.x₀ = n`. The hypothesis now sits in (ii). The proof of (i) writes α = h(w0,w0) and uses v_p(α): a Ledger
remark (`rem:P5.S3.R05.L2.ledger`) records the two missing sentences (empty system when no localised lattice of the
local genus contains w0; otherwise α ∈ O_{F,(p)}∖{0}).

### P5.S3.R14.L1 — DEVIATION, corrected

`VolIndep D := LatticeIndep D ∧ IsometryTransport D ∧ VolEqOfIsometric D` (IsometryTransportFrames.lean:48–75):
`LatticeIndep`: for every unimodular L, `IsVolMeas D W P Q μ ↔ IsVolMeas D (withLat W L) P Q μ` (the normalised
measure itself does not depend on L0; frames are already universally quantified inside `IsVolMeas` via `AllSome`).
`IsometryTransport`: an isometry e with `CarriesLat` gives `φ : HA W₁ ≃ₜ* HA W₂` (conjugation by the frame matrix of
e) matching rational points, normalised measures (`μ ↔ μ.map φ`) and fundamental domains. `VolEqOfIsometric`:
under `VolTie`, isometric spaces have equal `vol`. The printed statement had only the consequences for the number
vol(W); the two clauses are now stated. The last two paragraphs of the printed proof prove them.

## Remarks (no change)

* R14: within the definition the letters B (balls B_{P,Q}(ρ) and Borel sets B_τ) and c (measures c_{P,Q} and a
  scaling factor) are used for two objects, but one of each pair is a bound variable with a different decoration; left
  as is.
* R05.D1 uses α both as the density symbol α_p and as an argument (Siegel's notation); left as is.
* R08 (ii), telescoping clause: the Lean `MassTelescope` is outside the cone, but the clause follows at once from the
  ratio for M ≥ 3 (indices l ≥ l0+1 ≥ 3).
