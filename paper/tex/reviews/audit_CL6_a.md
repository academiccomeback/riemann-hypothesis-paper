# Statement audit, batch CL6_a (re-audit of results changed or added by the closing editor, 30 Nov 2026)

Scope: the 45 labels listed in the batch scope (P6_S2, P6_S3, P6_S4_a, P6_S5_b, P6_S6_a, P6_S6_e, P6_S6_g, P6_S7_a, P6_S8_c, P6_S8_d). Each printed statement was compared with the Lean statement of the first root on its Lean line (`rhq.py sig/src`), unfolded through the definitions and structures it uses. For results changed only through a definition or citation, the changed definition or cited result was checked against Lean.

Files changed: `sections/P6_S4_a.tex` (two definition paragraphs), `sections/P6_S8_c.tex` (statement of res:P6.S8.R05.L9), `sections/P6_S8_d.tex` (rem:P6.S8.R09.standing). All three recompile: 0 undefined control sequences (`build/P6_S4_a_audit`, `build/P6_S8_c_audit`, `build/P6_S8_d_audit`).

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P6.S2.R03.rem | Formalism.MainNotions.TaylorLogMetric.IsChi (theta_B: Formalism.L2.Ker.IsThM / thM) | EXACT | -- (theta_B, kernel K_B, N_B, kappa_B, Lambda_B, admissible two-torsion, SplitK primes all match the Lean definitions) | -- |
| res:P6.S2.R06b.L4 | GlobalTheory.SigmaConj.sgStar_facts | EXACT (stronger in (i): the constant s is identified as s_Lambda, which the printed proof establishes) | -- | -- |
| res:P6.S2.R06b.L5 | GlobalTheory.JetConj.JetRel | EXACT ((e) also gives p ~ p~, trivially from p(0) and p' = q) | -- | -- |
| res:P6.S2.R06b.L6 | GlobalTheory.T.galois_taylorSeries_canonicalOddTheta_all (= galSg) | EXACT | -- | -- |
| res:P6.S2.R06b.L7 | GlobalTheory.JetConj.galois_translate_sgStar (= gal1) | EXACT | -- | -- |
| res:P6.S2.R08.rem | (remark; refers to GlobalTheory.PdvKm.kmapRat_kerEntC') | EXACT | -- (KerEntHyp does carry `LevFree` hypotheses; cited res:P7.S5.R13 (K2), res:P7.S5.R19.L3, res:P3.S4.R08a (A8) exist and say what is claimed) | -- |
| res:P6.S3.R02 | GlobalTheory.ChainOnto.LevFacts | EXACT ((a) = LevFacts clause by clause, levS = levG; (b),(c),(e)-(h) = FinDim, MetEx, ParOfVal, EigSpan, ParIndep, ParBound; (j) partly SoftQ, rest proved in text) | -- | -- |
| res:P6.S4.R02.L7 | GlobalTheory.T.core_chain_pre_steps_exist_of_depth_congruence (DepFixed -> PreOK; DepFixed = T.dependence_fixed) | EXACT | -- | -- |
| res:P6.S4.R04.L8 | GlobalTheory.T.doublingMap_span_dense_heisenbergStable | EXACT | -- | -- |
| res:P6.S4.R04 | GlobalTheory.T.downNe_of_eulerRight_doubling (hypothesis ResidueKilled.DM) | DEVIATION | doubling hypothesis: the growth clause reused s_1 (the point of the section) as the bound variable "for every s_1", and k, r (ranks of the point) as pole order and radius; Lean `DM` has `forall s0, exists k, EisRegularAt ... s0 k` for the section at s1 | growth clause rewritten with s_2, a_0, delta_0 and "not only at the point s_1 of the section" |
| res:P6.S4.R04.L5 | PositivityTheory.Rg.Rsw.Kplug.res_killed' | DEVIATION | same doubling hypothesis | same edit |
| res:P6.S4.R04.L6 | GlobalTheory.Core.Rk.Exh.zeta_eq_integral_integrand_nc | DEVIATION | same doubling hypothesis (its proof needs regularity at an arbitrary point) | same edit |
| res:P6.S4.R03 | GlobalTheory.AdSpan.range_thF | DEVIATION | family law (tie, clause `ok`): printed "image is split and lies outside S_b and Q_kappa"; Lean `SplitOff` also requires the conjugate place to lie outside S_b u Q_kappa (printed hypothesis weaker) | defined "split off S" (P != conj P, neither in S) and used it |
| res:P6.S4.R03.L3 | GlobalTheory.IoExtremal.ioExt | DEVIATION | same family-law definition | same edit |
| res:P6.S5.R11 | GlobalTheory.LowRow.AdelC | EXACT (changed setting checked: (R5) K_V = Lev(beta_V, L_V), chi_V = chi_{L_V} match DIV.lev / levFn with datV; citations exist) | -- | -- |
| res:P6.S5.R11.L4 | GlobalTheory.LowRow.LiftIsCuspC | EXACT | -- | -- |
| res:P6.S5.R11.L5 | GlobalTheory.LiftRows.SourceLevelLawC | EXACT (explicit K_xi, chi_V of (R5) = parLev + rTup in H, levFn with s = 1) | -- | -- |
| res:P6.S5.R11.L6 | GlobalTheory.LiftRows.InnerProductFormulaC | EXACT (m_rho = Lev.IsMinf: Haar, OmegaDensity minfDensity(r) = 2^{-r(r-1)/2}; unique) | -- | -- |
| res:P6.S5.R11.L10 | GlobalTheory.LiftRows.LevelIndexNormC | EXACT | -- | -- |
| res:P6.S5.R11.L12 | GlobalTheory.LowRow.FormalDegreeUpperC | EXACT | -- | -- |
| res:P6.S5.R12 | GlobalTheory.BigTop.LambdaLowerBound2 | EXACT (citation change: res:P14.S4.R14b defines point and point conditions; res:P14.S4.O00b (a),(b) contain lambda_j(tau,varpi,v)) | -- | -- |
| res:P6.S6.R08 | GlobalTheory.RowClaim.Big | EXACT for (a) (all 18 Hida conditions vs HidaSetting fields, IsWeilFull, IsPsi, QGuard, ESerTie/HasLabel/zOf, IsStdChar); (b) checked for grid characters, pairs, splitting characters (attChr), PA; weight set of W^+ and real vectors NOT CHECKED in detail | -- | -- |
| res:P6.S6.R10.L1 | GlobalTheory.CoefBase.core | EXACT | -- | -- |
| res:P6.S6.R10 | GlobalTheory.CoefBase.coefBase (+ CoefPsi.coefPsi) | EXACT (hypotheses of (b) = models_inf, models_cX, models_prX, W.Over R, PosOnb) | -- | -- |
| res:P6.S6.R42.L16 | GlobalTheory.MiTop.TailColumnRecursion.pos_0 | EXACT (valuation data supplied by the real package, as in linkTail_of_topReadAt_alt) | -- | -- |
| res:P6.S6.R42.L17 | GlobalTheory.StepVecLaw.stepVec_lifts | EXACT | -- | -- |
| res:P6.S6.R42.L18 | GlobalTheory.GoodFix.thDn_act | EXACT as far as checked ((a) Y-stages: liftsExist_chain; (c) mem_multT_withP_iff; (d) thDn_shift, ChainEquiv.step, stepY; (e) lift_levelP_alt); (b) and the s_X / P_W clauses of (a) only traced to companion names, NOT CHECKED in detail | -- | -- |
| res:P6.S6.R42.L19 | GlobalTheory.T.itSpans_MY_succ | EXACT | -- | -- |
| res:P6.S6.R42.L1 | GlobalTheory.MiS.RealPackAlt | EXACT (citation: node gap defined after res:P6.S3.R01 = NodeGap) | -- | -- |
| res:P6.S6.R43e.L7 | ReciprocityTheory.ChartRestriction.DS.coefWeightedN | EXACT (q0 = min(p,q) = q_v here) | -- | -- |
| res:P6.S6.R43f.L5 | Formalism.L2.SG.Pf.Level.ratLevi_holds (RatLevi, PsiProd) | EXACT (the extra "S_inf x S_f is a subgroup" is proved in the text) | -- | -- |
| res:P6.S6.R43f.L6 | Formalism.L2.SG.PoincareInHH.Cut.MultPoly | EXACT | -- | -- |
| res:P6.S7.R02.L1 | GlobalTheory.NormExact.IsExact.reads_om | EXACT | -- | -- |
| res:P6.S7.R02.L2 | GlobalTheory.T.cosetVector_orthogonal_translate_finite_point | EXACT ((b) with the Lean hypotheses on L_B and f_0 discharged by (a) and exists_adelicTheta_reads_curveThetaFunction) | -- | -- |
| res:P6.S7.R03.L1 | GlobalTheory.NormExact.exact_dictionary | EXACT (specialised to c = O_K, the only case defined in (N5)) | -- | -- |
| res:P6.S8.R05.L5 | GlobalTheory.TraceDiagonal.trace_eq_integral_diagonal | EXACT (Lean: pseudometric; printed metrizable is a special case) | -- | -- |
| res:P6.S8.R05.L6 | GlobalTheory.T.siegel_compact_translate_bound | EXACT | -- | -- |
| res:P6.S8.R05.L7 | GlobalTheory.T.regular_semisimple_conjugate_unipotent_translate | EXACT (stronger: conjugating element in N_D(F) rather than G(F); proved in text) | -- | -- |
| res:P6.S8.R05.L8 | MainStatements.WeightKernel.Dec.decay_holds | EXACT (frameFlag = single subspace X_{<=j}; root = r_j) | -- | -- |
| res:P6.S8.R05.L9 | GlobalTheory.T.weightedOrbitalIntegral_GL_zero_of_radical_integrals | DEVIATION | printed hypothesis 0 < rank(eps) < n is not in Lean (any idempotent) | hypothesis removed; the degenerate case noted (trivial); proof unchanged and covers it |
| res:P6.S8.R05.L10 | MainStatements.WeightKernel.vanish | EXACT (IsWeight supplied by `weight` under IsUGroup, IsRegSS, IsProperOrbit) | -- | -- |
| res:P6.S8.R09.L3 | GlobalTheory.CuspIntertwiner.existsUnique_intertwiner | EXACT | -- | -- |
| res:P6.S8.R09.L4 | GlobalTheory.CuspRepr.exists_allMaps | EXACT | -- | -- |
| res:P6.S8.R09 | GlobalTheory.T.twisted_multiplicity_one | EXACT for the changed parenthesis (citation res:P14.S2.R30ba exists: automorphic realisation of a point, component "indefinite realisation") | -- | -- |
| rem:P6.S8.R09.standing | (remark, no Lean line; Lean structure GlobalTheory.LiftRows.Given) | DEVIATION | (S5) described Formalism.IndefR.FWT.QHalf as "a half-integrality condition"; QHalf says that two primes of a place set containing the same rational prime lie over the same prime of O_K | (S5) rewritten to state QHalf; the six groups otherwise match Given (core, params, irr, types, guard, gapR) |

Counts: 45 audited; 38 EXACT; 7 DEVIATION; 0 WRONG. No proof became incomplete; no Ledger remark added.

## Details for DEVIATION results

### res:P6.S4.R04, res:P6.S4.R04.L5, res:P6.S4.R04.L6 (doubling hypothesis, paragraph "Hypotheses" of P6_S4_a)

Lean (`ResidueKilled.DM`, DmOfHyp.lean:13-23):
```
∀ (s₁ : ℂ) (φ : GA D (dblSp V) → ℂ), φ ∈ degPS V a μ s₁ →
  (EisContinues V (flat V a φ s₁) ∧ ∀ s₀, ∃ k, EisRegularAt V (flat V a φ s₁) s₀ k) ∧ ...
```
and `GlobalTheory.Eis.EisRegularAt Φ s₀ k`: there are r > 0 and H with H s g = (s - s₀)^k · eisCont Φ s g on the punctured ball, H holomorphic in s, jointly continuous, and |H s g| ≤ C · height(g)^N.

The printed clause read "section φ ... at a point s_1, ... (for every s_1 there are k ≥ 0, r > 0, C and N such that H(s,g) = (s - s_1)^k E(g,s;φ) ...)": the same letter s_1 named the point of the section and the bound point of regularity, and k, r are the fixed ranks of the point (fault (d)). Read with s_1 fixed, the hypothesis only gives regularity at the section's point, which is weaker than Lean and does not cover the use in the proof of res:P6.S4.R04.L6 (regularity at an arbitrary s_1). Corrected to "for every s_2 ∈ C, not only at the point s_1 of the section, there are an integer a_0 ≥ 0, a radius δ_0 > 0, C and N such that H(s,g) = (s - s_2)^{a_0} E(g,s;φ) ...".

### res:P6.S4.R03, res:P6.S4.R03.L3 (family laws, paragraph "Real data" of P6_S4_a)

Lean (`Formalism.IndefR.Bridge.FamTie`, field `ok`): `∀ t P, P ∈ A.ok t ↔ SplitOff (pl P) (S ∪ Qt t)`, with
```
def SplitOff (P : Pl E) (S : Set (Pl E)) : Prop :=
  conjIdeal P.asIdeal ≠ P.asIdeal ∧ P ∉ S ∧ ∀ Q ∈ S, Q.asIdeal ≠ conjIdeal P.asIdeal
```
The printed tie said "its image is split and lies outside S_b and the finite set Q_κ", omitting that the conjugate place must also lie outside S_b ∪ Q_κ; the later family law "every place split off S_b" (`fam_pl_onto`, also `SplitOff`) used the term without definition. Both statements (`range_thF`, `ioExt`) take `R.IsFam` as hypothesis. Corrected by defining "split off S" exactly as `SplitOff` and using it in the tie. The printed proofs state that the family laws are not used, so no proof is affected.

### res:P6.S8.R05.L9

Lean (`GlobalTheory.T.weightedOrbitalIntegral_GL_zero_of_radical_integrals`): hypotheses `ε * ε = ε` and `∀ g, g ∈ N ↔ ε * (g.1 - 1) * (1 - ε) = g.1 - 1`; no condition on the rank of ε. The printed statement added "0 < rank ε < n" (a weaker printed statement, still true). Corrected by removing it and noting that for ε ∈ {0,1} one has N_ε = {1}, the hypothesis forces φ = 0, and the assertion is trivial; every step of the printed proof is valid in that case (N_ε trivial, P_ε = H).

### rem:P6.S8.R09.standing

Lean (`GlobalTheory.LiftRows.Given`, field `guard : FWT.QGuard R`):
```
def QGuard R := QHalf R ∧ ∀ t, ∀ PP ∈ R.Q t, ((QS * q * absNorm ccK : ℕ) : 𝓞 E) ∉ PP.asIdeal
def QHalf R := ∀ t, ∀ PP ∈ R.Q t, ∀ PP' ∈ R.Q t, (∃ p prime, p ∈ PP ∧ p ∈ PP') →
  PP.asIdeal.comap (𝓞 K → 𝓞 E) = PP'.asIdeal.comap (𝓞 K → 𝓞 E)
```
The remark described the first conjunct as "a half-integrality condition", which is not what `QHalf` says. Corrected to "any two prime ideals of one place set of the real links which contain the same rational prime lie above the same prime ideal of O_K". The other groups (S1)-(S4), (S6) agree with the fields `core`, `params`, `irr`, `types`, `gapR` (gapR: 100 r^4 ≤ λ_τ(n) - λ_τ(n+1) for n+1 < r).

## Not checked in full

- res:P6.S6.R08 (b): the weight set and the formula for (W^+, ρ^+) beyond the root names (`coefPlus`, `ChiGrid.La`), the real vectors, and the internals of grid choices other than PA, were not unfolded.
- res:P6.S6.R42.L18: clause (b) (independence of the level lift) and the s_X and P_W stages in clause (a) were traced only to companion names on the Lean line, not unfolded.
- res:P6.S5.R11, res:P6.S5.R12, res:P6.S6.R10, res:P6.S8.R09: as the scope allows, only the changed setting, definitions or citations were re-audited; the unchanged conclusions were found exact by the earlier audit.
