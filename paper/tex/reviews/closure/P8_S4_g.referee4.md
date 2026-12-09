# Referee 4 report (9 Dec 2026): `P8_S4_g` (`P8.S4.R31`, pointwise bounds and Bessel bounds)

Independent referee of the third-pass additions (`L7`, `L8`, `L9`, the new proof of Step 4(i) of `L2`) and of the fourth-pass work (`L10`, `L11`, `L12` to `L18`, `rem:P8.S4.R31.read`, `rem:P8.S4.R31.ledger`). Every Lean declaration was read in this run (`rhq.py sig/src`, `rhx.py deps/kids/users`); the list is in the section "REFEREE 4" of `sections/P8_S4_g.evidence.md`. Build `P8_S4_g_ref4`: OK, 71 pages, 0 undefined control sequences, 0 multiply defined labels.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
| :--- | :--- | :--- | :--- | :--- |
| `res:P8.S4.R31.L7` | `GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum` | EXACT | (a), (b), (c) match the three roots field by field (`IsPolyDeg`, `principalHermitianLattice`, `LimBd`, `fpmSh`, `shP`, `AdmW`, `normC`; (A) = `BesselXiIntegrable` = `B.XiExists`) | none |
| `res:P8.S4.R31.L8` | `GlobalTheory.WigSh.exists_shifted_types_lower_bound` | DEVIATION | (b): `AmapsShExists` allows arbitrary first type sequences `up`, `um` of the shifted places; the paper wrote $P^\pm=(\dots,\mathbf u^\pm,\mathbf u'^\pm)$, which with the $\mathbf u^\pm$ of (a) makes (b) vacuous for $N_0>0$ and does not cover its use in (c) (first sequence $\mathbf u$). (a), (c) exact; $C_b$ of (c) is that of `P.top_lift_exists` = `res:P8.S4.R07.L18`(ii), as printed | (b) now: $P^\pm=(k,r_S,\mathsf T,\mathsf T',\mathbf u_\pm,\mathbf u'^\pm)$ for arbitrary real sequences $\mathbf u_\pm$ |
| `res:P8.S4.R31.L9` | `Formalism.FourierDecayAlt.P.lemma_s_of_parts` | EXACT | stronger form, correctly proved: Lean has $\exists C_2,C_4$; the witnesses are $\max(3/\pi,40.5/\pi)=40.5/\pi$ (`lemmaSOfSteps` with `stepUp`) and $40+C_\Lambda+C_2+2C_3(C_0+9)$ (`JetConstSq.main`); (b) is `normaliser_across_places` composed with `JetBoundShifted.main` | none |
| `res:P8.S4.R31.L10` | `GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero` | EXACT | (b), (c) carry the hypothesis (A) which their roots do not need (harmless); $C_2=40.5/\pi$ is the witness inside `PointwiseBoundDecay.main` | none |
| `res:P8.S4.R31.L11` | `GlobalTheory.T.wordBound_compactSupportCoefficients` | EXACT | the instance $a=0$ of the conditional root, with `basicLiftAll_zero` (`BasicLiftAll`, `WordBound` unfolded) | none |
| `res:P8.S4.R31.L12` | `GlobalTheory.HatTaylorPlus.taylor_plus` | EXACT | definitions paragraph checked against `HatHyp`, `Q.NFData.Rel`, `Q.NFData.QQ`, `MulRel`, `hats`, `bset`, `ssn`, `nfSpan`, `basics`, `rh`, `rhv`, `SameFns`, `Comparison₂`, `M.Up`, `TL.siteOps` | none |
| `res:P8.S4.R31.L13` | `GlobalTheory.T.normalForm_actualOperators_algebraicHypotheses` | EXACT | (b) gives the explicit constant $\sum_\rho\abs{f(\rho)}$ where `PtB` has $\exists C$ (stronger, proved on the page); sign $(-1)^{k-l_0}$ = `M.sgn`; extra hypothesis $k\ge2$ harmless | none |
| `res:P8.S4.R31.L14` | `GlobalTheory.HatNF.SmoothLift.opApply_JF` | EXACT | threshold = `JF.TransportedAlt`; extra $g\in G$ harmless | none |
| `res:P8.S4.R31.L15` | `GlobalTheory.HatNF.TodaLift.ahat_apply` | EXACT | (i) is stated for any $L'$ with the site operators, functions and number of an actual level datum (Lean: $L$ actual); the hats depend only on these, so this is immediate | none |
| `res:P8.S4.R31.L16` | `GlobalTheory.HatNF.polyLift_ahat` | EXACT | the printed order/degree $\le r$ is stronger than the Lean $N$, $8(r+1)N$; proved in the text | none |
| `res:P8.S4.R31.L17` | `GlobalTheory.HatNF.LiftR.group_identity` | EXACT | degree $\le N$ in (b) from `MirrorLift.coef_poly`; $u=Y+\frac{N-1}2$ is `Q.uC k r 0 Y` | none |
| `res:P8.S4.R31.L18` | `GlobalTheory.HatNF.LiftR.polyLift_rh` | EXACT | (a) is stated with $c_{\rm st}(y)$ where `db_pow_rh` has `QQi L st 0 y 0 0` (equal for real $y$; (a) is proved on the page directly for $c_{\rm st}$); (b) for real $y$ only | none |
| `rem:P8.S4.R31.read` | (remark) | EXACT | unchanged in pass 4; references `res:P8.S5.R14.L4`(a), `res:P8.S5.R14.L6`(a) (constant 100), `res:P6.S6.R43d` ($120N^3$) verified | none |

Not fully re-derived (accepted at the level checked): the definitions of $\operatorname{AA}_m,\operatorname{AA}^\vee_m$ against `C3.AAop`/`C3.AAvop` beyond the coefficient convention, and the constants of the rules (L), (T) in the proof of `L15`.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
| :--- | :--- | :--- | :--- | :--- |
| `res:P8.S4.R31.L2` | SOUND | - | new Step 4(i) (continuity, Fubini, identification at $\tau=(1,1)$) matches `res:P8.S4.R27.L14`(ii) and `BetaInfA.betaInf_eq_of` | none |
| `res:P8.S4.R31.L7` | SOUND | - | Laplace/commutator computation, eigen-splitting and Gram block argument re-done | none |
| `res:P8.S4.R31.L8` | SOUND | minor | Step 2: "$a$ appears once" in the index count; it appears twice for $0<a<n$, harmless as $d_a=1$ | none |
| `res:P8.S4.R31.L9` | SOUND | - | Plancherel factor, $3\pi\Lambda^2$, lattice sum 40.5 and constant $C_4$ re-done | none |
| `res:P8.S4.R31.L10` | OPEN | major | (1) The list of inputs from `rem:P8.S4.R07.ledger` omitted the degree of the plane wave (`P.degree_of_plane_wave`, used directly by `planeWave_grid_bound_lemma`), the vector isomorphism (`KB.VIsoCpt`, here `waveIsometry_of_radial`) and the compact-support slice regularity of item (L6) (`P.slice_compact_support_coefficient`, called by `posAt_of_cptCoef_of_xiExists`, `latticeSum_of_cptCoef`, `np_psd`, `shiftedPairing_bound_lemma_4`, `LiftBoundCpt.slice_cv`, `radHead_of_cpt`). (2) In (b) the germ data at a single place (families $U(x)$, $A(x)$, block positivity, limits for `res:P8.S4.R07.L13`(b), and the two rates) are asserted with pointers, not derived; the top-level rate is `LatticeGerm.top_core` (about 135 lines), a single-place copy of `GermRateSplit.top_core` of item (L4) upstream, not the upstream declaration. Entry `LatticeGerm.germAtPD_of_cptCoef` (55 dom). | (1) repaired: first paragraph of the proof lists the inputs exactly (items (L1), (L2), (L3), (L4), (L6) upstream), (c)(i) names the slice regularity. (2) not repairable in this run: one sentence in (b) says the germ data are stated, not derived; new Ledger item (L1) |
| `res:P8.S4.R31.L11` | SOUND | minor | uses `res:P8.S4.R27.L18`(ii) (`P.normal_form_actual`), whose steps are open in item (1) of `rem:P8.S4.R27.L2.ledger`; the Ledger did not say so | Ledger item (I3) added |
| `res:P8.S4.R31.L12` | SOUND | - | Taylor rule, $(\mathrm R_D)$, $(\mathrm R_{\rm inv})$, span closure and the identities for $\mathrm{rh},\mathrm{rh}^\vee$ re-done | none |
| `res:P8.S4.R31.L13` | SOUND | minor | the choice of $Y_0$ with distinct $x_\rho(Y_0)$ cites the proof of `res:P8.S4.R21.L7` | none |
| `res:P8.S4.R31.L14` | SOUND | - | | none |
| `res:P8.S4.R31.L15` | SOUND | - | recursions of Steps 2--4 checked; constants of (L), (T) not recomputed | none |
| `res:P8.S4.R31.L16` | SOUND | minor | invariance cites "the argument of the proof of" `res:P8.S4.R27.L20`(i) | none |
| `res:P8.S4.R31.L17` | SOUND | - | | none |
| `res:P8.S4.R31.L18` | SOUND | - | (a), (c) re-done; (b) rests on the chain recursion, Ledger (I2) | none |

Outline test: the part of `L10`(b) between the Gram realisation and `res:P8.S4.R07.L13` is an outline (objects $U(x)$, $A(x)$ not defined, key limits asserted); counted as one outline, now marked in the text and in the Ledger. All other proofs pass: each step is on the page, an earlier numbered result, an Appendix A entry, or a pointer to a small declaration whose statement is what the sentence says.

## LEDGER REMARKS

`rem:P8.S4.R31.ledger` (one remark, label kept), after this run:

- (L1), restored in narrowed form (the fourth-pass editor had reclassified the germ inputs of `L10`(b) as inherited): the single-place germ data of `L10`(b); entry `GlobalTheory.LatticeGerm.germAtPD_of_cptCoef` (55 dominated declarations), with `LatticeGerm.rate_low` (applies `P.germ_at_place`) and `LatticeGerm.rate_top`/`top_core` (applies `P.phi_zero_hermitian_curvature` with the shared `GermRateSplit.vec_om`, `rho_bound`).
- (I1) inherited: `rem:P8.S4.R07.ledger` items (L1), (L2), (L3), (L4) and the compact-support case of (L6); all still open there today (read in `P8_S4_f.tex`). Previously it named only (L1)--(L4).
- (I2) inherited, unchanged: item (3) of `rem:P8.S4.R27.L2.ledger` (still present in `P8_S4_d.tex`; the label is not in `label_index.tsv`, so it is named in `\texttt`).
- (I3) inherited, new: item (1) of the same remark, through `res:P8.S4.R27.L18`(ii) used in `L11`.

The opening sentence no longer claims that every argument of this unit is on the page. Two sentences of the proof of `res:P8.S4.R31` (first paragraph; paragraph (T4) of (D)) were adjusted to point to item (L1). Inherited items resolved: none (no upstream item has closed).

## CHANGED BY THE REFEREE

res:P8.S4.R31.L8

## REQUESTS TO OTHER FILES

- `P8_S4_f.tex`, `rem:P8.S4.R07.ledger`: item (L6) (compact-support case, `P.slice_compact_support_coefficient`) is also an input of `res:P8.S4.R31.L10` (29 users in its cone, including the positivity `GlobalTheory.WeightedFormPos.posAt_of_cptCoef_of_xiExists`); item (L4) might mention that `GlobalTheory.LatticeGerm.top_core` is a single-place copy of `GermRateSplit.top_core`.
- `P8_S4_d.tex`: `rem:P8.S4.R27.L2.ledger` is cited by `P8_S4_g` (items (1) and (3)); please add it to `label_index.tsv` so that it can be cited by `\cref`.
- `P16_S15.tex` (Appendix D): the entry for `rem:P8.S4.R31.ledger` should read: one open item of its own, (L1) (`GlobalTheory.LatticeGerm.germAtPD_of_cptCoef`, 55 dominated declarations), and inherited items `rem:P8.S4.R07.ledger` (L1)--(L4), (L6), `rem:P8.S4.R27.L2.ledger` (1), (3).
