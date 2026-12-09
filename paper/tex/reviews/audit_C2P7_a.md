# Statement audit C2P7_a (2 Dec 2026)

Files: `sections/P7_S4_b.tex`, `sections/P7_S5_c.tex`, `sections/P7_S5_d.tex`.
Scope: the 35 results listed in the batch (added or changed on 1 Dec by the second closing pass, or corrected by the
audits FC7_01 / FC7_02 / FC13_01). Every first Lean root was read with `rhq.py sig/src`; the structures and predicates
it uses were unfolded (listed per row). The closure and referee2 reports were treated as claims and re-checked.

Totals: 35 audited; 34 EXACT, 1 DEVIATION (corrected), 0 WRONG, 0 NOT CHECKED. One proof needs repair (stale
cross-reference, Ledger added). Build after the edit: `P7_S5_d_audit` OK, 30 pages, 0 undefined control sequences,
0 multiply defined labels (168 undefined references to other files, expected). `P7_S4_b` and `P7_S5_c` were not
changed.

## Table

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| P7.S4.R09.L7 | `Formalism.DworkPowerSeriesWeights.substitution_weight_bound` (`SubstWt`) | EXACT | (b) = `SubstWt` with `pi = |p|` (`MonoWtGe`: `‖c‖ ≤ pi^(w - dot n r)` is `v(c) ≥ w - <n,r>`); Lean allows an infinite target index set, the paper takes it finite (special case). (a),(c),(d),(e) checked against `MulWtLe`, `RadMono`, `ExpWtLe`, `LogStep`, `factValA` (integer `a`; real `A` via floor, as the proof says). FC7_01 renaming of the index letter confirmed. | none |
| P7.S4.R09.L8 | `...generalized_log_weight` (`GenLogWeight`) | EXACT | `genLog` is `Σ_e p^{-e} Y_{π^e v}^{p^{2e}}`; `rho l = 1/(l^2-1)`. (b) `GenLogInverse` gives existence of a two-sided inverse; the printed uniqueness is a correct stronger form (a left inverse equals any two-sided inverse by associativity). Doubled-variable log = `letterLog` (`(b, s-2e)`). | none |
| P7.S4.R09.L9 | `...lemmaS` (`LemmaS`) | EXACT | `BHyp` unfolded = (G1)–(G4) (`Unram`, `torus` with `lw`, `NoLowBidegree`, `de1`/`de2` with `s0,s1,s2,s1',s2'`, `letterLog`); `IsBiPower` = bi-power. | none |
| P7.S4.R09.L10 | `...pure_cross_term_weight` (`PureCross`) | EXACT | (a) = `PureCross` (`pureMon` = pure, `n ≥ 1` = `NeZero d`); (b) = `jet_collapse` (`mapDomain lt` = `lt_*`); (c) = `frame_pure_formula` (needs `lt i ≠ lt j`); (d) = `FramePure` with `frameM`. | none |
| P7.S4.R09.L11 | `...lemma_R_log_loss` (`LemmaRA`) | EXACT | `g` is any right inverse of `entLog` (= L^{-1}); bad-exponent hypothesis is `¬MonoWtGe` = `v < 1/(p-1) - ρ|μ'|`. | none |
| P7.S4.R09.L12 | `...thmAJetA` (`ThmAJetA`) | EXACT | (J1)–(J5) = the five hypotheses (`frameTop`, `Dl`, `capL`, `spec`); `topTerm`, `Wcap`, `dTop`, `Fnum`/`maxFlow` (= `F`, `mf`) unfolded. | none |
| P7.S4.R09.L13 | `...theorem_A_frame` (`ThmAFrame`) | EXACT | `lab s` injective with image E(s), `e s` injective into non-top rows, `lam` integral with the Frobenius relations, unit determinant; `jetPair`, `minorProd` = ⟨Q_I,·⟩. | none |
| P7.S4.R09.L5 | `...thmAGauss` (`ThmAGauss`) | EXACT | `frameJet`, `thetaZ` (= J_I(Θ*)), `jetPairPoly`, `idM`; `N1 : ℕ`, `2 log_p a + 2 ≤ N0 - 1`. FC7_01 correction (`N_0 ≥ 1`, `N_1 ≥ 0`, p prime) confirmed. | none |
| P7.S4.R09.L6 | `...oneLetterGauss` (`OneLetterGauss`) | EXACT | `thetaOne` (= Θ^{*,1}, `oneLog` = L^{id}), `frameJetOne`; `h_c ≤ N0`, no lower bound. FC7_01 correction confirmed. | none |
| P7.S4.R11.L7 | `UpperTheory.exists_nonneg_dual_fnum_sub_le_of_demand_near_mul` | EXACT | l ≥ 5 natural (no primality), d ≥ 2, `IsDualAll` (all odd i), `Fnum`. | none |
| P7.S4.R11.L8 | `UpperTheory.OrbitRadiiBounds.radii` | EXACT | `IsResidueClassZero` (cls = inertClass), `hP ≠ 0`, `IsRadii p (posPl)`, `kindBC` (= Z_BC when not signal), `FOrb` (via `lpF_eq` = letter gain), `Ent.size`, `Shape` (= (Sh1)–(Sh10)). Lean does not need p prime; the paper's restriction is its domain of the class notion. | none |
| P7.S4.R11.L9 | `UpperTheory.norm_mfact_mul_coeff_le_of_B0S` | EXACT | `IsPos`, `HasThetaProductForm`, `ShapeS`, `beS`, `logS` (π(y,ı) = (y^{+2(n0-1)},ı)), `BHyp`, `IsRadii`. (The formal variables y_s of β_r and the points y ∈ 𝒴 share a letter; unambiguous, not changed.) | none |
| P7.S5.R11.D1 | `Formalism.L2.Ker.KerRead` (definition) | EXACT | Unfolded `KerRead`, `KerRead.Th`, `KerRead.Hyp`, `Seam` (`push`, `pt`, `lat`), `Amb` (its `cD`, `chiF` play no role), `LamC`/`AC`/`BC` (`perO`, `homO`, `twist₂`, `expS`, `laV`, `embH`), `thC` (vol = 1), `xiL`, `xiS`, `hatS`, `brk`, `opU`, `sumU`, `alphaQ`, `qOf`, `altE`, `HV`, `repsOf`/`IsReps`, `relIdx` (= [Λ₂:Λ₁∩Λ₂]), `LatInt`, `IntOff`, `SNum`, `TorS`, `area`. | none |
| P7.S5.R11.L16 | `Formalism.L2.Ker.reading_is_kernel` (`ReadIsKer`) | EXACT | conclusion = `GL3Theta.IsKer` with e = e^χ, T = torus of B (special case of Lean's arbitrary T, e). | none |
| P7.S5.R11.L8 | `GlobalTheory.Ggeo.KerComb.comb_of_tied` | EXACT (stronger) | Lean assumes the reading hypothesis `t.Hyp`; the paper assumes (Hyp*). Correct stronger form: Lean's own chain is (Hyp) → `IsKer` (= (Hyp*)) → `kernel_combination_form` (`IsKer` + `TransAlg` + admitted → `IsComb`); (Alg) = `AlgTAll`. | none |
| P7.S5.R11 | `GlobalTheory.T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius` | EXACT (stronger) | (Hyp*) for `t.Hyp` (as for L8); one β_w per place (Lean: `be w r`, but its proof sets `be w r = be w`); all j<m (Lean adds `Even (N_i N_{i+1})`, automatic). `BeFam`, `EvenConditionsInert`, `ofKer`, `BeOK`, `LevelFree`, `AdaptedTh`/`AdPl`, `HostAt` hypothesis checked. | none |
| P7.S5.R11.R1 | remark | EXACT | (a)–(d) agree with `ambOf`, `KerEntTied.Hyp`, `AdPl` (includes `ramD`), the parity side condition, and with R11.P1 / R20.L1 (3)–(5). | none |
| P7.S5.R13.L1 | `Formalism.MainNotions.DIV.Inh.orbit_admissible_of_split_bound` | EXACT | `OrbitParityCond`, `OrbOK` (five, even, two). | none |
| P7.S5.R13.L2 | `GlobalTheory.Ggeo.KerComb.comb_of_tied` | EXACT (statement); proof stale | Statement = Lean. The proof says the implication (Hyp) ⇒ (Hyp*) "remains open in Ledger res:P7.S5.R11.LG"; that remark was deleted on 1 Dec and the implication is now res:P7.S5.R11.L16. | Ledger remark `res:P7.S5.R13.L2.ledger` added after the proof |
| P7.S5.R13.L14 | `GlobalTheory.T.subst_unitary_logarithmic_coordinates` | EXACT | `CurveData` (contains 5 ≤ p), `HostLog`; γ conditions identical. | none |
| P7.S5.R13.L15 | `GlobalTheory.T.exponentShape_of_integralClass_oneLetter` | EXACT | `nP D p = 1`, `ThetaExpansionRealPlaces`. | none |
| P7.S5.R13.L16 | `UpperTheory.exists_unit_quotient_of_normOne_unramified_ultrametric` | EXACT | `OwOK (2n)`, `TrDual (2n)` (sum over even s.val = Σ_{m<n} σ^{2m}), `UnrOK` = Frobenius lift. | none |
| P7.S5.R13.L17 | `UpperTheory.stdSeries_orbit_coordinate_change_of_odd_inert` | EXACT | `linS` (ColDefs) = lin_{r,ρ,a,b}; reps condition on R; `LocBasis`+`Orthonormal`. | none |
| P7.S5.R13.L18 | `UpperTheory.integral_mvExp_sum_logS_of_odd_period` | EXACT | Lean allows any finite R (paper: a system of representatives, special case); `HasThetaProductForm` = theta product form of D1 (a) (`BHyp` = (B)_{k0,ζ}, `logS` = L^Pl). | none |
| P7.S5.R13.L5 | `GlobalTheory.T.thetaExpansionRealPlaces_stdSer_of_adm'` | EXACT | (a) = first root (`hP = 0`); (b) = `UpperTheory.lattice_pairs_odd_degree_isometric` (`Odd (nP)`); `IsComb` w.r.t. the same B, χ. | none |
| P7.S5.R13.L19 | `GlobalTheory.GoodModelFive.goodModel_five` | EXACT (stronger) | The three Lean roots assume `ThLoc.Inputs`; they use only `Inputs.jInt` and `Inputs.modelTwo`, which are the unconditional theorems `ThLoc.cm1` and `goodOrdinaryModelAtTwo_cmLattice_seven_mod_eight` (= R05 (i), (ii)), so the unconditional printed form is correct. `CmOK` (incl. d prime, d ≡ 7 mod 8: host prime). | none |
| P7.S5.R13.L20 | `GlobalTheory.T.normalisedThetaFamily_normalised_all_places` | EXACT (seam-free form) | Lean is stated after transport along an arbitrary seam with `s.Ok` (`s.laF`, `s.flatV` are relabellings of coordinates by `iT`); `LatAt` and `LocNorm` unfolded ([·:·]_rel convention matches `relIdx`). A seam with `Ok` exists for every point (E with its conjugation, K a number field containing the images of the embeddings, iT = id), so the printed seam-free form is equivalent. Existing Ledger unchanged. | none |
| P7.S5.R13.L21 | `GlobalTheory.T.integralJets_normalisedThetaCombinations_away_d` | EXACT | `Inputs` ⇐ (Alg) by `ThLoc.inputs_of_algT`; seam as for L20 (the conclusion `JetsInt` does not involve it); `p ≠ d`, `p = 3 → d % 3 = 2`. | none |
| P7.S5.R13.L7 | `GlobalTheory.T.jetIntegralityBis_ofKer_of_hyp` | EXACT | `JetIntegralityBis` = (K8) (parity automatic); `Inputs` ⇐ (Alg). | none |
| P7.S5.R13.L22 | `GlobalTheory.EmbSepUnram.embSep` (`GD.EmbSep`) | EXACT | identical hypotheses and conclusion. | none |
| P7.S5.R13.L23 | `GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime` | EXACT (seam-free form) | `IsEigenFrame` unfolded; modulus `ι(i√d)`; `IotaExt`, `IsDgen`, `StdBases`; frame matrix = `κ · chgB` (`chgB` unfolded: [τ=τ_z] (P'^λ)_{bb'} ((P^λ)^{-1})_{a'a}). Seam as for L20. | none |
| P7.S5.R13.L24 | `GlobalTheory.T.shape_normalisedThetaCombinations_dualBases_at_d` | DEVIATION (corrected) | The statement assumed CM data a₀,b₀,c₀,λ₀ with L_cm = Λ_{c,δ} ("as in L19 with L_cm = Λ_{c,δ}"), which the Lean root does not have; the proof chooses them itself, and its user (proof of L8) supplies none. `ShapeD` and `stdSer κ` unfolded and match (K9) and std^κ. | hypothesis on a₀,b₀,c₀,λ₀ removed ("𝔠 and δ as in L19") |
| P7.S5.R13.L8 | `GlobalTheory.T.kernelDatum_thetaSeries_shape_at_d_adaptedBases` | EXACT | `ThetaKernelShapeAtD` = (K9); (Hyp), (Ad) = `t.Hyp`, `t.Adapted`; `Inputs` ⇐ (Alg). | none |
| P7.S5.R13 | `GlobalTheory.PdvClose.at_of_true_columns` | EXACT (stronger) | `Pdv.At` = (K1)–(K4) ∧ ∃(ep,be,sg) (K5)–(K10); the printed "signs −1" is what the Lean proof supplies. (H1) = `ColNorm` (`j ≤ m-2+1` = `j ≤ m-1` since `Ranks.two_le_m`); (H10) for the point's diagrams implies Lean's "for every entry datum" (row lengths prescribed by `Ent.nu_row`). (CM-a)–(CM-d) = `AlgTAll`, `GenusOneModelExistsLattice`, `Rep.CurveDict`, `IntInert`. | none |
| P7.S5.R13.rem | remark | EXACT | (K6), (K8), (K9) are ∀ parameters in Lean (L6, L7, L8 roots); `Shape` does not involve (ep,be,sg); the Lean proof uses ep, be of R11 at every place. | none |

## Details

### P7.S5.R13.L24 — DEVIATION (corrected)

Lean (`ShapeNormalisedThetaCombinationsDualBasesAtDStatement.lean:16-18`):

`Inputs → ∀ D cc δ, IsCurveIdeal D cc → IsDiscriminantTwelfthRootOfIdealLattice D cc δ → ∀ B χ, IsChi D χ → ∀ X s, s.Ok → ∀ N N' L L', admitted → ∀ p lm, p = D.host.d → ∀ cD, IsDgen D cD → ∀ P P' κ, StdBases lm L P → StdBases lm L' P' → (∀ τ, ‖κ τ‖ ≤ ‖lamC lm (cD τ)‖) → ∀ F, IsComb D B.tor (B.eNat χ) lm L L' F → ShapeD D p (stdSer D lm κ P P' F)`.

No a₀, b₀, c₀, λ₀ and no `CmOK`/`cmL … = lamOf` hypothesis occur (they do occur in the roots of L19, L20, L23). The
printed statement listed "𝔠, δ, a₀, b₀, c₀, λ₀ as in L19 with L_cm = Λ_{𝔠,δ}" among its data: a weaker statement,
still true, but L8 applies L24 without such data. The proof of L24 already opens with "choose a₀, b₀, c₀, λ₀ with
L_cm = L(a₀,b₀,λ₀) = Λ_{𝔠,δ}" (`Formalism.L2.Ker.KS.exists_cmOK`), so it stays complete. Correction: "𝔠 and δ as in
L19". The conclusion: `ShapeD` = ∃ S, ‖S‖ ≤ p^{1/2}, ∃ u : A → ℂ_p with ‖u‖ ≤ 1, ∃ Hurwitz-integral series with
Θ = exp(−S Σ_t u_t Σ_{a,b} y_{(0,t),a,b} y_{(1,t),a,b}) · series; `stdSer κ` substitutes
x_{τ,b,a} ↦ Σ_j κ_τ chgB(τ,b,a; z,a₁,b₁) y_j = the printed std^κ. Both agree with the printed text. The seam
hypothesis is handled as for L20.

### P7.S5.R13.L2 — proof repair (statement EXACT)

`comb_of_tied : AlgTAll → … → t.Hyp → ∀ u μ w, LevFree … → ∀ i < m, ∀ c c', admitted … ∧ IsComb … (pSer (lam w) (Th i c c'))`
matches the statement. The proof's sentence "the implication from (Hyp) to (Hyp*) … remains open in Ledger
\cref{res:P7.S5.R11.LG}" cites a label deleted by the P7_S5_c closure of 1 Dec (it now yields an undefined
reference) and calls a proved step open: (Hyp) ⇒ (Hyp*) is res:P7.S5.R11.L16 (`Formalism.L2.Ker.reading_is_kernel`).
No mathematical gap; the Ledger remark `res:P7.S5.R13.L2.ledger` records the sentence to be replaced.

### Notes on the stronger and seam-free forms (EXACT)

- P7.S5.R11.L8, P7.S5.R11: stated under (Hyp*) where the Lean roots assume (Hyp). Lean's
  `Formalism.L2.Ker.kernel_combination_form` derives `IsComb` from `IsKer` (= (Hyp*)), `TransAlg` and admissibility,
  and `exists_beFam_evenConditionsInert_of_kerEnt` uses (Hyp) only through `comb_of_tied`; the printed proofs follow
  this route.
- P7.S5.R13.L19: the hypothesis `GlobalTheory.ThLoc.Inputs` of the three roots is used only through its fields `jInt`
  and `modelTwo` (`intro hIn …; hIn.jInt …`, `hIn.modelTwo …`), which `inputs_of_algT` fills with the
  unconditional theorems `cm1` and `goodOrdinaryModelAtTwo_cmLattice_seven_mod_eight`.
- P7.S5.R13.L20, L21, L23 (and L24): the roots quantify over a fields datum X and a seam s with `s.Ok` and state the
  result for `s.laF B.tor L L'` (= the preimage of La(L,L') under `s.flatV`, a relabelling of coordinates by
  `s.iT`) and for `z ↦ e(s.flatV z)`. `LatAt`, `IsEigenFrame` and `ShapeD`/`JetsInt` are invariant under that
  relabelling (the form `hSc` and the standard lattices are coordinatewise), and a seam with `Ok` exists for every
  point, so the printed seam-free statements are equivalent to the Lean ones.

### Corrections of the earlier statement audit (FC7_01) re-checked

`res:P7.S4.R09.L7`, `L10`, `L11`, `L12` (index letter renamed from v to ı), `L5` (`p ≥ 3` prime, `N_0 ≥ 1`,
`N_1 ≥ 0`), `L6` (quantifiers, `|υ| = 1`, variables of U, the jet made explicit): all confirmed against the Lean.
