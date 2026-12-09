# Evidence for `P5_S1_b.tex` (units `P5.S1.R17` to `P5.S1.R20`, file order)

Section 1 of Part V (*"CM periods: the Chowla--Selberg formula in the form used"*), chunk 2 of 2 (`P5.S1.R17`–`P5.S1.R20`, plus helper lemma `P5.S1.R20.L1`).

**Evidence conventions.** `READ (body)` = Lean definition/structure body read field by field (`PROOF-READ` standard for definitions); `PROOF-READ` = full Lean statement and proof body read (and verified against `decls.sqlite` / `rhq.py`); `STATEMENT-READ` = declaration signature and dependent structures inspected. Source files live under `E:/Riemann Hypothesis/lean-archive/lean/src/`.

**Notation & formatting notes.**
- Consistent with `P2_S5.tex`, `P3_S4_a.tex`, `P5_S1_a.tex`, `P6_S2.tex`, and `P7_S5_e.tex`, the distinguished embedding of the host field $E\to\C$ is written $\phi_0$ (written $\varphi_0$ in early blueprint sketches).
- All local variables avoid the reserved letters of Blueprint C.1 / `macros.tex` ($x,\varepsilon,b,a,m,k,t,n,f,r,o,q,d,u,u_0,j$, keeping $d$ for the imaginary quadratic prime/discriminant parameter $-d$).
- Body-only check: `P5_S1_b.tex` omits `\documentclass`, `\begin{document}`, and `\section`, beginning directly with `P5.S1.R17`.

---

## Build Verification

- Standalone check (`python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S1_b.tex" --name P5_S1_b`, run after the final edit to `P5_S1_b.tex`):
  - Status: **OK** (`E:/Riemann Hypothesis/paper/tex/build/P5_S1_b/main.pdf`)
  - **Compiled page count: 6 pages** (planned sum of `est_pages` in `results_part5.jsonl`: ~3.7 pp; stays cleanly $\le 6$ pp).
  - Undefined control sequences: **0**
  - Multiply defined labels: **0**
  - Overfull `\hbox` > 10pt: **0** (max **8pt**)
  - Undefined references: **42** (18 unique external keys, all outside `P5_S1_b`: `res:A.1.2`, `res:A.1.7`, `res:A.8.1`, `res:A.9.7`, `res:P2.S5.R05`, `res:P3.S4.R01a`, `res:P3.S4.R01e`, `res:P3.S4.R02`, `res:P5.S1.R01`, `res:P5.S1.R05`, `res:P5.S1.R06`, `res:P5.S1.R07`, `res:P5.S1.R08`, `res:P5.S1.R11`, `res:P5.S1.R12`, `res:P5.S1.R13`, `res:P5.S1.R15`, `res:P5.S1.R16`; **0** internal undefined references).
  - Lean index verification (`verify.py`): all **49** declaration references across `\Lean{...}` (40) and `\LeanRef{...}` (9) resolve in `E:/Riemann Hypothesis/analysis/index/decls.sqlite` with **0** missing names.

---

## Unit-by-Unit Evidence

### `P5.S1.R17` (Definition, Origin `F`, Ready `A`) — $\log\Om$, the lines $\ell_\tau$, the mean log period
- **Declarations checked**:
  - `Formalism.MainNotions.TaylorLogMetric.chK` (`IsDiscriminantTwelfthRootOfIdealLattice.lean:11-15`), `logDerivativeAtOne` (`16-19`), `logOmVal` (`20-22`), `mmM` (`148-152`), `ellT` (`153-156`), `logMet` (`157-159`), `meanLogOm` (`160-166`) — `READ (body)`.
  - `GlobalTheory.IndefiniteRowSideFullHecke.MeanPeriodLogarithms.logOmVal_eq` (`MeanPeriodLogarithms.lean:19-26`) — `PROOF-READ`.
  - `Formalism.BasicNotions.Host.rdE` (`DataHost.lean:140-142`), `Host.v` (`143-145`), `Host.AA0` (`153-155`) — `READ (body)`.
- **Sketch vs. Lean**:
  1. Lean's `chK` uses `(quadraticChar (ZMod D.host.d)).ringHomComp (Int.castRingHom ℂ)` (Legendre symbol mod $d$) and sets $v:=\rd_E/2$ (`Host.v`), whereas the blueprint sketch writes $\chid$ and cites `P5.S1.R16` / `P5.S1.R01`; the text keeps $\chid$ and states explicitly that for prime $d\equiv 3\pmod 4$, quadratic reciprocity (`A.1.7`, `P5.S1.R16`) identifies the Legendre symbol mod $d$ with $\chid$, and `P5.S1.R05` / `A.1.2` give $L(1,\chid)\ne 0$ (as later cited in `P14_S4_a.tex`).
  2. Lean's `meanLogOm` selects $s\in\ell_\tau(M)\setminus\{0\}$ via `Classical.epsilon`; our definition writes the mean log period explicitly at any $s\in\ell_\tau(M)\setminus\{0\}$ with $[\ell_\tau(M):\cO_Ms]<\infty$, noting parenthetically that all $s\ne 0$ satisfy this (`R18`) and the value is independent of $s$ (`R19`).
  3. `D.host.AA0` is unfolded as $\mathfrak b^{-1}$.
- **Extra deps outside `deps`**: Uses `\cref{res:P2.S5.R05}`, `\cref{res:P3.S4.R01e}`, `\cref{res:P5.S1.R01}`, `\cref{res:P5.S1.R05}`, `\cref{res:P5.S1.R06}`, `\cref{res:P5.S1.R08}`, `\cref{res:P5.S1.R16}`, `\cref{res:A.1.2}`, `\cref{res:A.1.7}` in addition to `P3.S4.R02` (plus forward parenthetical cross-references to `R18` and `R19` within the definition).

### `P5.S1.R18` (Lemma, Origin `F`, Ready `B`) — The lines $\ell_\tau$ and the norm of $\mathfrak b$
- **Declarations checked**:
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.lineR_eq` (`CoeIdealDifferentNeZero.lean:25-61`), `index_lineR` (`62-79`), `dual_eq_inv_mul_different` (`13-19`) — `PROOF-READ`.
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.br_b_spec` (`LeadingConstantNeZero.lean:85-87`), `leading_constant_ne_zero`, `br_embT_injective`, `br_sigma_fix`, `br_embT_res`, `br_card_tau` (`LeadingConstantNeZero.lean`) — `PROOF-READ`.
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.absNorm_inv_mul_different` (`AbsNormInvMulDifferent.lean:15-34`), `natAbs_discr_eq` (`35-44`), `absNorm_galois_smul'` (`8-14`) — `PROOF-READ`.
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.sum_emb_dualBasis_complex` (`SumEmbDualBasisComplex.lean:42-69`) — `PROOF-READ`.
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.mem_imI_iff` (`LiftMOneExt.lean:41-89`), `map_mulLeft_den_span_image_eq_map_num` (`MapMulLeftDenSpanImageEqMapNum.lean:13-43`) — `PROOF-READ`.
  - `GlobalTheory.MeanPeriodClosed.two_log_brN` (`MeanLogPeriodChowlaSelberg.lean:17-57`) — `PROOF-READ`.
  - `GlobalTheory.InducedType.induced_type` (`InducedTypeThetaGenusOnePermutes.lean:74-76`), `galK_bijective` (`29-42`), `permutes` (`InducedTypeThetaGenusOnePermutes.lean`) — `PROOF-READ`.
  - `Formalism.MainNotions.StandardLatticesGL3.admG1` (`StandardLatticesGL3.lean:658-659`) — `READ (body)`.
- **Sketch vs. Lean**:
  1. The blueprint sketch wrote *"Assume the CM type $\Psi$ is induced from $K$ and $\sum_{\tau\in\Psi}\tau(y)=\varphi_0(\mathrm{tr}_{E/K}y)$."* In Lean (`GlobalTheory.InducedType.induced_type`), both the induced-CM-type property (`admG1`) and Galois permutation property under $\rho$ fixing $\phi_0(\Kd)$ are proved unconditionally for every point; we state them as part `(i)` of `R18`.
  2. Lean's `brN D` is $\mathrm N(\mathfrak b^{-1}\mathfrak D_{E/\Kd})$; part `(iii)` states both $\mathrm N(\mathfrak b^{-1}\mathfrak D_{E/\Kd})$ and its equality with $\mathrm N(\bar{\mathfrak b})=\mathrm N(\mathfrak b)$ explicitly, and part `(iv)` records both $\frac{2}{[E:\Q]}\log\mathrm N(\mathfrak b^{-1}\mathfrak D_{E/\Kd})$ and $\frac{2}{[E:\Q]}\log\mathrm N(\mathfrak b)$.
  3. Added `sum_emb_dualBasis_complex` to `\Lean{...}` since it executes the Dedekind-independence orthogonality step in part `(ii)`.
- **Extra deps outside `deps`**: JSON listed `deps: []`; text cites `\cref{res:P2.S5.R05}`, `\cref{res:P3.S4.R01e}`, `\cref{res:P3.S4.R02}`, `\cref{res:P5.S1.R17}` for notation and host axioms.

### `P5.S1.R19` (Theorem, Origin `R`, Ready `A`) — The mean log period equals $\log\Om$ (plus Remark `rem:P5.S1.R19.faltings`)
- **Declarations checked**:
  - `GlobalTheory.MeanPeriodClosed.meanPeriodAt` (`MeanLogPeriodChowlaSelberg.lean:58-83`), `meanPeriod` (`84-86`) — `PROOF-READ`.
  - `GlobalTheory.T.meanLogPeriod_chowlaSelberg` (`MeanLogPeriodChowlaSelbergStatement.lean:6-8`) — `STATEMENT-READ` (wraps `MeanPeriod`).
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.br_meanLogOm_eq` (`Period.lean:39-94`) — `PROOF-READ`.
  - `GlobalTheory.MeanPeriodGenerator.mean_logMet_eq` (`MeanLogMetricGeneratorEqMeanPeriod.lean:45-58`), `ellT_eq_span` (`10-44`) — `PROOF-READ`.
  - `GlobalTheory.EigenlineBaseChange.ellT_eq_span_of_le` (`IsIntegralCoeIff.lean:53-88`) — `PROOF-READ`.
  - `GlobalTheory.T.mean_logMetric_generator_eq_meanPeriod` (`MeanLogMetricGeneratorEqMeanPeriodStatement.lean:7-9`) — `STATEMENT-READ` (wraps `mean_logMet_eq`).
  - `GlobalTheory.MeanPeriodGenerator.IsDgen` / `Formalism.L2.Ker.IsDgen` (`ThDistC.lean:473-476`) — `READ (body)`.
  - `GlobalTheory.IndefiniteRowSideFullHecke.MeanPeriodLogarithms.MeanPeriodAt` (`MeanPeriodLogarithms.lean:11-13`), `MeanPeriod` (`15-17`) — `READ (body)`.
- **Sketch vs. Lean**:
  1. **Misplaced root excluded**: `GlobalTheory.KernelHalfS.kerSide_chainS` appears in `results_part5.jsonl`'s `lean_roots` for `P5.S1.R19`, but it is a consumer (Part XIII, already placed under `\cref{res:P13.S2.R10}` in `P13_S2_a.tex:295`) rather than part of `R19`; omitted from `\Lean{...}` of `R19`.
  2. Added `ellT_eq_span_of_le` and `ellT_eq_span` to `\Lean{...}` to cover the base-change / compositum argument proving $\ell_\tau(M)=\cO_Mc_\tau$ in part `(ii)`.
  3. Origin `R`: the proof reduces directly to `\cref{res:P5.S1.R16}` (hence `\cref{res:A.8.1}`) and `\cref{res:P5.S1.R18}`~(iii)--(iv), and Remark `rem:P5.S1.R19.faltings` explains the Faltings-height comparison with Deligne (Sém.\ Bourbaki~616), Nakkajima--Taguchi~1991, and Colmez~1993 (`RefCheck pending` from blueprint: exact theorem/page numbers deferred to Appendix~A/literature pass).
- **Extra deps outside `deps`**: Cites `\cref{res:P3.S4.R02}` and `\cref{res:P5.S1.R05}` (in the remark) in addition to `P5.S1.R07`, `P5.S1.R08`, `P5.S1.R16`, `P5.S1.R17`, `P5.S1.R18`, `A.8.1`, `A.1.7`. (`P1.S5.R09` and `P2.S4.R01b` from JSON `deps` are used transitively via `P3.S4.R02` / `P2.S5.R05`, not cited directly.)

### `P5.S1.R20.L1` (Helper Lemma, Origin `F`) — Degree of rank-one hermitian lines and different-dual ideals
- **Declarations checked**:
  - `GlobalTheory.lineHerm` (`OneMulConjFracOneEqInvDifferent.lean:19-31`) — `READ (body)`.
  - `GlobalTheory.deg_lineHerm` (`OneMulConjFracOneEqInvDifferent.lean:32-75`), `absNorm_extendedHom` (`82-97`), `exists_fractionalIdeal_eq_span_image` (`98-108`), `meanLog_comp` (`109-117`), `log_absNorm_conjFrac` (`118-131`), `log_rootDiscr_tower` (`132-146`), `two_mul_deg_lineHerm_different` (`154-173`) — `PROOF-READ`.
- **Notes**: Split out cleanly before `P5.S1.R20` because `R20`~(a) delegates the Arakelov degree computation on rank-one fractional ideals $\cO_L\tau(\mathfrak A\mathfrak D_{E/K})$ directly to `two_mul_deg_lineHerm_different`, which has standalone structure.

### `P5.S1.R20` (Proposition, Origin `R`, Ready `B`) — Abelian-scheme form of Chowla--Selberg (Lie lines)
- **Declarations checked**:
  - `GlobalTheory.chowla_selberg_of_mean_log` (`OneMulConjFracOneEqInvDifferent.lean:189-217`), `chowla_selberg_lie_lines` (`218-245`), `rootDiscr_eq_sqrt` (`185-188`) — `PROOF-READ`.
  - `GlobalTheory.CM.EllExists.exists_ell_pos` (`ExistsCmEllipticCurveIntegersWithPeriod.lean:78-125`) — `PROOF-READ`.
  - `GlobalTheory.cmCurve_of_uniformisation` (`CmEllipticCurveExistsOfUniformisation.lean:32-67`), `half_one_add_sqrt_quadratic` (`22-31`) — `PROOF-READ`.
  - `GlobalTheory.cmCurve_closed` (`ExistsCmEllipticCurveWithPeriod.lean:17-20`) — `PROOF-READ`.
  - `GlobalTheory.ringOfIntegers_sqrt_neg_three_mod_four` (`RingOfIntegersSqrtNegThreeModFour.lean:166-211`), `GlobalTheory.NormHom.lieNormSq_comp` (`LieAlgebraSquaredLengthCompPairingHom.lean:61-102`), `GlobalTheory.CM.exists_normalised_polarisation` (`ExistsNormalisedPolarisation.lean:18-88`), `GlobalTheory.PrimNorm.hasGen_iff`, `lbIso_iff` (`ExistsPrimitiveNormalisation.lean:47-100`) — `PROOF-READ`.
  - `GlobalTheory.IsPolFibre`, `IsVecOver`, `IsLieNormSq`, `CMCurve` (`LogHermFormOfUnitDiscriminant.lean:21-51`) — `READ (body)`.
  - `GlobalTheory.CM.LamEq`, `WeilEq`, `OK`, `wK`, `Ell` (`IsDiffOf.lean:16-40`) — `READ (body)`.
  - `ReciprocityTheory.ChartRestriction.G.Geo.Tor.Host` (`TwoWeightEqOneAddRoot.lean:14-27`) — `READ (body)`.
  - `GlobalTheory.T.exists_numberField_defining_cm_curve_homs` (`ExistsNumberFieldDefiningCmCurveHomsStatement.lean:8-72`), `T.exists_cmAdjoin_action_of_equation` (`ExistsCmAdjoinActionOfEquationStatement.lean:9-11`), `T.isIntegral_derivative_curve_hom_good_reduction` (`IsIntegralDerivativeCurveHomGoodReductionStatement.lean:8-10`) — `STATEMENT-READ` (consummated inside `cmCurve_of_uniformisation` and `exists_ell_pos`).
- **Sketch vs. Lean**:
  1. Lean's `chowla_selberg_lie_lines` carries `hC : CMCurve` (`LogHermFormOfUnitDiscriminant.lean:35-51`), which Lean discharges unconditionally in `GlobalTheory.cmCurve_closed` via `cmCurve_of_uniformisation` using `thetaUnifAV_all`, `polBaseChange_holds`, and `homExtension_semiAbelian_dvr_unconditional`. Accordingly, `R20` states `(a)`--`(c)` unconditionally without leaving `CMCurve` as an unexpanded hypothesis.
  2. Included both `chowla_selberg_of_mean_log` as part `(a)` and `exists_ell_pos` (integral $\Z[\omega_E]$-action and primitive cubical polarisation $\mathcal L\cong D_2(\mathcal L;\mathrm{id}_A,\alpha(\omega_E))$ with adjointness for prime $d\equiv 7\pmod{16}$ and $\cO_E/\cO_{\Ep}$ unramified) as part `(c)`.
  3. Used exact Mumford cubical difference bundle notation $D_2(\mathcal M;f_1,f_2):=(f_1+f_2)^*\mathcal M\otimes f_1^*\mathcal M^{-1}\otimes f_2^*\mathcal M^{-1}\otimes e_T^*\mathcal M$ (`cubeLB`), matching `LamEq` and `Ell.prim`.
  4. Origin `R`: part `(a)` reduces to `\cref{res:P5.S1.R05}`~(ii) (`\cref{res:A.8.1}`); parts `(b)` and `(c)` reduce the abelian-scheme uniformisation, Galois rigidity, DVR extension of homomorphisms over $\cO_M$, Weil-pairing adjointness, and theorem of the cube to `\cref{res:P5.S1.R11}`, `\cref{res:P5.S1.R12}`, `\cref{res:P5.S1.R13}`, `\cref{res:P5.S1.R15}`, and `\cref{res:A.9.7}`.
- **Extra deps outside `deps`**: Cites `\cref{res:P2.S5.R05}`, `\cref{res:P3.S4.R01a}`, `\cref{res:P5.S1.R01}`, `\cref{res:P5.S1.R11}`, and `\cref{res:A.9.7}` in addition to `P5.S1.R05`, `P5.S1.R12`, `P5.S1.R13`, `P5.S1.R15`, `A.8.1` (and helper `P5.S1.R20.L1`).

---

## STATEMENT PASS

All Lean predicates and structures in `P5.S1.R17`–`P5.S1.R20` were read and unfolded into standard mathematical language; zero Lean identifiers appear in printed theorem statements:

| Lean predicate / structure | Location | Mathematical meaning printed |
|---|---|---|
| `…TaylorLogMetric.chK` | `IsDiscriminantTwelfthRootOfIdealLattice.lean:11-15` | Legendre symbol mod $d$ (identified with $\chid$ since $d\equiv 3\pmod 4$ is prime) (`R17`~(a)) |
| `…TaylorLogMetric.logOmVal`, `Host.rdE`, `Host.v` | `IsDiscriminantTwelfthRootOfIdealLattice.lean:20-22`, `DataHost.lean:140-145` | $\gamma+\log(\pi/v)-\re\LdL{\chid}$ with $v=\rd_E/2$ and $\rd_E=\abs{d_E}^{1/[E:\Q]}$ (`R17`~(a)) |
| `…TaylorLogMetric.mmM`, `ellT`, `logMet`, `meanLogOm`, `Host.AA0` | `IsDiscriminantTwelfthRootOfIdealLattice.lean:148-166`, `DataHost.lean:153-155` | $\cO_M$-span $\mathfrak m(M)$ of $(\sigma_{\tau'}(\alpha))_{\tau'\in\Pl}$ ($\alpha\in\mathfrak b^{-1}$), slice $\ell_\tau(M)$, log-metric $\log(\pi\abs{\rho(s)}^2/\operatorname{area}(\Lambda^\rho))$, mean log period (`R17`~(b)--(c)) |
| `GlobalTheory.InducedType.induced_type`, `StandardLatticesGL3.admG1` | `InducedTypeThetaGenusOnePermutes.lean:74-76`, `StandardLatticesGL3.lean:658-659` | Pairwise distinct $\sigma_\tau$ exhausting $\Hom_\Kd(E,\C)$, $\sum_\tau\sigma_\tau=\phi_0\circ\operatorname{Tr}_{E/\Kd}$, and permutation $\pi_\rho$ under $\rho$ fixing $\phi_0(\Kd)$ (`R18`~(i)) |
| `brN` (via `br_b_spec`, `two_log_brN`) | `LeadingConstantNeZero.lean`, `MeanLogPeriodChowlaSelberg.lean:17-57` | $\mathrm N(\mathfrak b^{-1}\mathfrak D_{E/\Kd})=\mathrm N(\bar{\mathfrak b})=\mathrm N(\mathfrak b)$ (`R18`~(iii)--(iv)) |
| `…MeanPeriodAt`, `…MeanPeriod`, `IsDgen` | `MeanPeriodLogarithms.lean:11-17`, `ThDistC.lean:473-476` | Mean log period equals $\log\Om$ for all $M,\tau$, and generator family $(c_\tau)$ spanning $\ell_\tau(M_0)=\cO_{M_0}c_\tau$ (`R19`) |
| `GlobalTheory.lineHerm`, `deg` | `OneMulConjFracOneEqInvDifferent.lean:19-75` | Rank-$1$ hermitian line $\cO_L\tau(\mathfrak A\mathfrak D_{E/K})$ with Arakelov metric $\langle y,y'\rangle_{\sigma}=\nu(\sigma\circ\iota)\overline{\sigma(y)}\sigma(y')$ and degree (`R20.L1`) |
| `GlobalTheory.IsPolFibre`, `IsVecOver`, `IsLieNormSq` | `LogHermFormOfUnitDiscriminant.lean:21-32` | Polarised complex pullback $(P',\varphi',v')$ along $s\colon R\to\C$ and Lie squared norm $\pi\re((w')^{\mathsf T}H_s\overline{w'})$ via Appell--Humbert uniformisation (`R20`) |
| `GlobalTheory.CMCurve` | `LogHermFormOfUnitDiscriminant.lean:35-51` | Discharged unconditionally via `cmCurve_closed` into statement `(b)` (`R20`~(b)) |
| `GlobalTheory.CM.Host`, `OK`, `wK`, `Ell`, `LamEq`, `cubeLB` | `TwoWeightEqOneAddRoot.lean:14-27`, `IsDiffOf.lean:16-40` | Prime $d\equiv 7\pmod{16}$, unramified CM extension $\cO_E/\cO_{\Ep}$ with $(2\omega_E-1)^2=-d$, integral $\Z[\omega_E]$-action, adjointness and primitivity via $D_2$ (`R20`~(c)) |

---

## DELEGATED TO THE FORMALIZATION

Every inline `(formalized as \LeanRef{...})` pointer in `P5_S1_b.tex` is listed below (9 routine verifications, all `PROOF-READ`):

1. `GlobalTheory.InducedType.galK_bijective` (`Development/AbelianVarietyTheory/Proofs/FoundationProofs/InducedTypeThetaGenusOnePermutes.lean:29-42`) — `PROOF-READ` — Routine bijection $\Pl\to\Gal(E/\Kd)$ via $\mathrm{gal}^{-1}$ restricting elements $g\in G$ with $g_2=1$ (`P5.S1.R18`~(i)).
2. `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.dual_eq_inv_mul_different` (`Formalism/LocalToGlobal/GlobalTheory/GL3/CubicFields/DifferentIdeal/CoeIdealDifferentNeZero.lean:13-19`) — `PROOF-READ` — Standard Dedekind trace-dual formula $I^*=(I\mathfrak D_{E/\Kd})^{-1}$ over $\cO_\Kd$ (`P5.S1.R18`~(ii)).
3. `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.mem_imI_iff` (`Formalism/LocalToGlobal/GlobalTheory/GL3/CubicFields/DifferentIdeal/LiftMOneExt.lean:41-89`) — `PROOF-READ` — Direct fractional-ideal membership check $s\in\cO_M\sigma_\tau(J)\iff s\,\sigma_\tau(\beta)\in\cO_M\ \forall\beta\in J^{-1}$ using a partition $1=\sum_\iota\alpha_\iota\beta_\iota$ from $JJ^{-1}=\cO_E$ (`P5.S1.R18`~(ii)).
4. `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.map_mulLeft_den_span_image_eq_map_num` (`Formalism/LocalToGlobal/GlobalTheory/GL3/CubicFields/DifferentIdeal/MapMulLeftDenSpanImageEqMapNum.lean:13-43`) — `PROOF-READ` — Direct algebraic bookkeeping showing multiplication by $\sigma_\tau(c)$ ($cJ=I_{\mathrm{num}}\subseteq\cO_E$) maps $\ell_\tau(M)$ onto $I_{\mathrm{num}}\cO_M$ (`P5.S1.R18`~(iii)).
5. `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.absNorm_galois_smul'` (`Formalism/LocalToGlobal/GlobalTheory/GL3/CubicFields/DifferentIdeal/AbsNormInvMulDifferent.lean:8-14`) — `PROOF-READ` — Routine verification that a field automorphism preserves the ideal norm, giving $\mathrm N(\bar{\mathfrak b})=\mathrm N(\mathfrak b)$ (`P5.S1.R18`~(iii)).
6. `GlobalTheory.isKroneckerChar_quadraticChar` (`Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsIsKroneckerCharOfDiscr.lean:448-452`) — `PROOF-READ` — Direct quadratic-reciprocity check identifying the Legendre symbol modulo prime $d\equiv 3\pmod 4$ with the Kronecker character $\chid$ (`P5.S1.R19`~(i)).
7. `GlobalTheory.rootDiscr_eq_sqrt` (`Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/OneMulConjFracOneEqInvDifferent.lean:185-188`) — `PROOF-READ` — Direct three-line computation $\rd_K=\abs{-d}^{1/2}=\sqrt d$ (`P5.S1.R20`~(a)).
8. `GlobalTheory.ringOfIntegers_sqrt_neg_three_mod_four` (`Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/RingOfIntegersSqrtNegThreeModFour.lean:166-211`) — `PROOF-READ` — Standard integral-basis verification $\cO_K=\Z[(1+\vartheta)/2]$ for squarefree $d\equiv 3\pmod 4$ (`P5.S1.R20`~(b)).
9. `GlobalTheory.half_one_add_sqrt_quadratic` (`Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/CmEllipticCurveExistsOfUniformisation.lean:22-31`) — `PROOF-READ` — Elementary algebraic computation verifying $\omega_K^2+\frac{1+d}{4}=\omega_K$ from $2\omega_K=1+\vartheta$ and $\vartheta^2=-d$ (`P5.S1.R20`~(b)).

---

## Ledger Entries

None: all real arguments in `P5.S1.R17`–`P5.S1.R20` (and helper `P5.S1.R20.L1`) are either proved following the formalization (`Origin F`) or explicitly reduced to earlier results and Appendix~A (`Origin R`: `A.8.1`, `A.9.7`). Note `rem:P5.S1.R19.faltings` cites Deligne (Sém.\ Bourbaki~616), Nakkajima--Taguchi~1991, and Colmez~1993 heuristically (`RefCheck pending` carried from the blueprint for final theorem/page verification).


---

## REVIEW RESPONSES

All issues identified in `E:/Riemann Hypothesis/paper/tex/reviews/P5_S1_b.review.md` were verified against the Lean source and repaired in place in `P5_S1_b.tex`:

1. **`P5.S1.R17`**: Clarified that quadratic reciprocity identifies the Legendre symbol modulo~$d$ with the Kronecker character $\chid$ for~$-d$ (`P5.S1.R01`), cited `\cref{res:P3.S4.R02}` alongside `\cref{res:P3.S4.R01e}` for $\sigma_\tau:=\phi_0\circ\mathrm{gal}^{-1}(\tau)$, and added `Formalism.BasicNotions.Host.v` to `\Lean{...}` (now 41 `\Lean` declarations + 9 `\LeanRef` pointers = 50 total, all `PROOF-READ` / `READ (body)` and verified in `decls.sqlite`).
2. **`P5.S1.R18`**: Replaced "all $\Kd$-embeddings $E\to\C$" / "$\Hom_\Kd(E,\C)$" with "all embeddings $E\to\C$ extending $\phi_0|_\Kd$" in `(i)` and its proof; fixed the scoping wording in `(ii)` to "containing $\sigma_{\tau'}(E)$ for all $\tau'\in\Pl$, and every $\tau\in\Pl$"; noted $1\in\Pl$ gives $\sigma_1=\phi_0$ so $\phi_0(E)\subseteq M$; and expanded the dual-basis substitution in `(ii)` (`e_l` via $(z_\iota,\lambda_\iota)$ and $\beta_\iota$ in $(e'_l)$) so $\sum_\iota\sigma_\tau(\beta_\iota)\sigma_\kappa(z_\iota)=\delta_{\tau,\kappa}$ and $w_\kappa=\sum_\tau w_\tau\delta_{\tau,\kappa}$ are explicit.
3. **`P5.S1.R19` (and Remark `rem:P5.S1.R19.faltings`)**: Fixed the **major sign error** in `rem:P5.S1.R19.faltings`: the left-hand side of `P5.S1.R19`~(i) equals $+2\deg(\ell_\tau(M))$ (not $-2\deg(\ell_\tau(M))$) in the Arakelov degree convention of `P5.S1.R20.L1` (`ConjSymm.lean:48-50`). In proof `(ii)`, made explicit the reduction $y\in\ell_\tau(M')\iff y\sigma_\tau(\bar\alpha)\in\cO_{M'}$ ($\alpha\in\mathfrak b^{-1}$) via `P5.S1.R18`~(ii), `mem_imI_iff`, and $(\mathfrak b^{-1}\mathfrak D_{E/\Kd})^{-1}=\overline{\mathfrak b^{-1}}$, noted $1\in\mathfrak b^{-1}$ ensures $\mathfrak I$ is a non-zero integral ideal, and renamed $\zeta$ to $z$.
4. **`P5.S1.R20.L1`**: Fixed the **statement deviations** (moved $\nu\colon\Hom(L,\C)\to(0,\infty)$ into `(a)` to eliminate the letter clash with $\nu\colon\Hom(M,\C)\to(0,\infty)$ in `(b)`; relaxed $K$ from quadratic to an arbitrary number field in `(b)` matching `GlobalTheory.two_mul_deg_lineHerm_different`), and fixed the **major factor-of-$2$ error** in proof `(b)`: $\log\mathrm N(\mathfrak D_{E/K})=[E:\Q](\log\rd_E-\log\rd_K)$ gives $2\log\mathrm N(\mathfrak A\mathfrak D_{E/K})=[E:\Q](\log\rd_E-\log\rd_K)$ (rather than $\frac12[E:\Q](\log\rd_E-\log\rd_K)$); also noted $\mathfrak A\ne(0)$ and the extensions $L/E$ via $\tau$ and $L/M$ via $\iota$.
5. **`P5.S1.R20`**: Fixed the **statement deviations**: restored `principally polarised` in the preamble and `(b)` (matching `Out.PolAV` / `KTriv`); resolved the $\tau_C/\tau$ letter clash in `(a)` by renaming $\tau\colon E\to L$ to $\kappa\colon E\to L$; added `at $s|_{\cO_M}$` in `(b)`(2); replaced $A_S$ by $A$ and named $p_1,p_2\colon A\times_{\cO_M}A\to A$ in `(c)`; clarified `extending $W$ (meaning $\alpha(\omega_E)_M=W$) with $\alpha(\omega_E)$ acting on $v$ by $w$`; and clarified `(1)--(3)` in `(c)` holds for every CM field $E'\supseteq K$ in `(a)`. Note on `(a)`: the text's "for some $\sigma\colon K\to\C$ and class points $\tau_C\in\mathbb H$" is mathematically equivalent to Lean's `∀ σ τ` in `chowla_selberg_of_mean_log` via `P5.S1.R05`~(ii) and `P5.S1.R01.rem` (and Lean's proof only evaluates at one chosen pair). In proof `(b)`, clarified $\sigma_0(K)\subseteq\Bbbk\subseteq M$, `R13`~(i) on $(P,P)$, $(P,Q_C)$, $(Q_C,P)$, $L_{0,s|_{\cO_\Bbbk}}$ / $L_{C,s|_{\cO_\Bbbk}}$, and cited `P5.S1.R12`~(iii) and `A.8.8` for uniformisation existence and unimodularity of $\im H_s$. In proof `(c)`, applied `(b)` directly to the given $K$, defined $H(z_1,z_2):=z_1^{\mathsf T}H_s\overline{z_2}$, derived $c(\bar z)=\overline{c(z)}$ from $\overline{\omega_E}=1-\omega_E$, and explained why $\mathcal L'$ keeps relative ampleness ($(\mathcal L')^{\otimes2}\cong\mathcal L^{\otimes2}$) and $\nu(s)$ (equality of complex Hermitian forms $H_s$).
6. **Extra dep note after repair**: `P5.S1.R20` now also cites `\cref{res:A.8.8}` explicitly in `(b)`'s proof (`P5.S1.R12`~(iii) already depended on `A.8.8`).
7. **Post-repair verification**: Recompiled with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S1_b.tex" --name P5_S1_b` and re-ran the SQLite declaration check (50/50 present, 0 missing).


---

## REVIEW 2 (PASS 3)

Independent proof-level second audit of `P5_S1_b.tex` (all 5 numbered units `P5.S1.R17`, `P5.S1.R18`, `P5.S1.R19`, `P5.S1.R20.L1`, `P5.S1.R20`, Remark `rem:P5.S1.R19.faltings`, and all `\Lean` / `\LeanRef` pointers) against the Lean 4 archive (`E:/Riemann Hypothesis/lean-archive/lean/src/`) and cited upstream statements (`P2_S5.tex`, `P3_S4_a.tex`, `P5_S1_a.tex`, `P15_S1.tex`, `P15_S8.tex`, `P15_S9.tex`).

### Lean Declarations Audited in Pass 3

- **`P5.S1.R17`**:
  - `Formalism.MainNotions.TaylorLogMetric.{logOmVal, chK, logDerivativeAtOne, mmM, ellT, logMet, meanLogOm, embT, liftM, lamConj, area, DataIn}` — `PROOF-READ` (bodies read in full).
  - `GlobalTheory.IndefiniteRowSideFullHecke.MeanPeriodLogarithms.logOmVal_eq` — `PROOF-READ`.
  - `Formalism.BasicNotions.Host.{rdE, v, AA0, emb, sigmaOf}` — `PROOF-READ` (bodies read in full).
- **`P5.S1.R18`**:
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.{lineR_eq, index_lineR, br_b_spec, absNorm_inv_mul_different, natAbs_discr_eq, sum_emb_dualBasis_complex, dual_eq_inv_mul_different, mem_imI_iff, mem_mmR_iff, fractional_ideal_dual_family, trace_dual_of_functional, map_mulLeft_den_span_image_eq_map_num, index_imI, index_imI_ext, index_image_ideal, absNorm_galois_smul', discr_K, br_embT_injective, br_embT_res, br_card_tau, leading_constant_ne_zero, brN}` — `PROOF-READ`.
  - `GlobalTheory.MeanPeriodClosed.two_log_brN` — `PROOF-READ`.
  - `GlobalTheory.InducedType.{induced_type, galK, galK_bijective, restrict_K, sum_eq_trace, permutes, sigmaOf_mul}` — `PROOF-READ`.
  - `Formalism.MainNotions.StandardLatticesGL3.{admG1, TraceMapNormalisation, EmbeddingPermutesTypes, FixK, cj}`, `Formalism.MainNotions.GL3Theta.InducedCMType` — `PROOF-READ` (bodies read in full).
- **`P5.S1.R19`**:
  - `GlobalTheory.MeanPeriodClosed.{meanPeriodAt, meanPeriod}`, `GlobalTheory.T.{meanLogPeriod_chowlaSelberg, mean_logMetric_generator_eq_meanPeriod}`, `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.br_meanLogOm_eq`, `GlobalTheory.MeanPeriodGenerator.{mean_logMet_eq, ellT_eq_span}`, `GlobalTheory.EigenlineBaseChange.{ellT_eq_span_of_le, span_eq_top}`, `GlobalTheory.Glob.{mem_ellT_iff, meanLogOm_eq_of_gen, ne_zero_of_span_eq}`, `GlobalTheory.PeriodMean.mean_log_period`, `GlobalTheory.isKroneckerChar_quadraticChar`, `GlobalTheory.isKroneckerChar_of_jacobiSym` — `PROOF-READ`.
  - `Formalism.L2.Ker.IsDgen`, `GlobalTheory.IndefiniteRowSideFullHecke.MeanPeriodLogarithms.MeanPeriodAt` — `PROOF-READ` (bodies read in full).
- **`P5.S1.R20.L1`**:
  - `GlobalTheory.{lineHerm, deg_lineHerm, two_mul_deg_lineHerm_different, absNorm_extendedHom, exists_fractionalIdeal_eq_span_image, meanLog_comp, log_absNorm_conjFrac, log_rootDiscr_tower, conjFrac}` — `PROOF-READ`.
  - `ReciprocityTheory.GeometryOfNumbersTheory.{deg, degreeOfFamily, meanLog, arakelovDegree_eq_degreeOfFamily}` — `PROOF-READ`.
- **`P5.S1.R20`**:
  - `GlobalTheory.{chowla_selberg_lie_lines, chowla_selberg_of_mean_log, cmCurve_of_uniformisation, cmCurve_closed, rootDiscr_eq_sqrt, discr_eq_neg_of_sq_eq, ringOfIntegers_sqrt_neg_three_mod_four, half_one_add_sqrt_quadratic, exists_quadraticField_sq_eq_neg, isLieNormSq_iff_eq_pi_div_covolume, hermForm_principal_dim_one, lattice_unif_fibre_eq_of_period, mean_log_lieNormSq_eq_mean_log_eta, exists_cm_curves_of_weierstrass_curves}` — `PROOF-READ`.
  - `GlobalTheory.log_pi_sub_mean_log_latticeNormDisc` — `STATEMENT-READ`.
  - `GlobalTheory.CM.EllExists.{exists_ell_pos, isQuadLattice_of_isGrpPullback, isQuadLattice_of_linear}` — `PROOF-READ`.
  - `GlobalTheory.CM.{exists_okAct_of_equation, exists_oAct_extend_dedekind, exists_normalised_polarisation, kTriv_of_lamEq, lamEq_of_weilEq, OK_isDedekindDomain_and_projective, EllConj.barK, EllConj.barK_wK_add, EllConj.bar_mem}` — `PROOF-READ`.
  - `GlobalTheory.CurveAdjoint.{lamEq_act_bar, map_bar}`, `GlobalTheory.PairingFibre.lamEq_weilEq_over_ring`, `GlobalTheory.IsoDescent.lbIso_of_field`, `GlobalTheory.PrimNorm.exists_normalised_bundle`, `GlobalTheory.NormHom.lieNormSq_comp`, `GlobalTheory.LieMultiple.quadratic_equation_of_derivative`, `GlobalTheory.HomUnique.hom_ext_of_lieBasis`, `GlobalTheory.AnyUnif.tangent_and_unimodular`, `GlobalTheory.HostModel.{bar_rt, cmHost_bar_halfIntegerGenerator}` — `PROOF-READ`.
  - `GlobalTheory.T.{exists_cmAdjoin_action_of_equation, exists_normalized_symmetric_ample_lb, cmAction_polarisedCurve_adjoint_conj, mean_log_lieNormSq_eq_mean_log_eta_alt, exists_numberField_defining_cm_curve_homs, curve_hom_ext_of_derivative_lieBasis, holomorphicUniformisation_tangent_unimodular_riemannForm, lineBundleIso_descends_field_to_dedekindDomain, weilEq_iff_hermForm_eq_complex, weil_pairing_eq_of_isomorphic_cube_pairings}` — `STATEMENT-READ` (wrappers over the `PROOF-READ` theorems above).
  - `GlobalTheory.{IsPolFibre, IsVecOver, IsLieNormSq, CMCurve, PureType.IsQuadLattice}`, `GlobalTheory.CM.{Ell, Ell.IsPrincipalAt, Ell.HasPeriod, OK, wK, LamEq, WeilEq}`, `ReciprocityTheory.ChartRestriction.G.Geo.Tor.{Host, HolUnif, HolUnif.IsAH, IsLieBasis, IsLieComb, hermForm}`, `ReciprocityTheory.ChartRestriction.G.Semi.cubeLB`, `ReciprocityTheory.ChartRestriction.G.Out.PolAV` — `PROOF-READ` (bodies read in full).

### Repairs Made in Pass 3

1. **`P5.S1.R20` proof `(b)` (major + minor)**:
   - Fixed the **off-by-$\log\pi$ error** at the end of proof `(b)`: previously the prose claimed `P5.S1.R15`~(b) equated $[M:\Q]^{-1}\sum_s\log\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})$ with the class-group mean of `P5.S1.R05`~(iii), which omits the $+\log\pi$ difference between $\frac16\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)})$ and $\ell(\Lambda_C)=\log(4\pi\im(\tau_C)\abs{\eta(\tau_C)}^4)$. Now displayed explicitly so subtracting from $\log\pi$ in $\log\nu(s)=\log\pi-\log\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})$ cancels $\log\pi$ and supplies the exact hypothesis of `(a)` (matching `log_pi_sub_mean_log_latticeNormDisc`).
   - Fixed the indexing typo $L_{0,\iota_M}\to L_{0,\iota_\Bbbk}$, renamed $t_C\to v_C$ (avoiding reserved letter $t$), made $\Delta(L_{C,s})=s(\delta_C)$ ($\delta_C=1$) and $\cO_K$-endomorphisms explicit so all four hypotheses of `P5.S1.R15`~(b) are verified, clarified complex-fibre universal-cover equality for $W^2+\frac{1+d}{4}\mathrm{id}_{A_M}=W$, and explained why comparing any uniformisation with `P5.S1.R12`~(iii) gives $d(\mathrm{ex})_0$ an isomorphism and unimodular $\im H_s$ on $\Lambda'$.
2. **`P5.S1.R20` proof `(c)` (major)**:
   - Made the construction of $\alpha_M\colon\Z[\omega_E]\to\End_M(A_M)$, its unique extension $\alpha\colon\Z[\omega_E]\to\End_{\cO_M}(A)$ over the Dedekind base $\operatorname{Spec}\cO_M$ (`A.9.7`~(e)), and $w\in\cO_M$ completely explicit.
   - Explained why $\overline{2\omega_E-1}=-(2\omega_E-1)$ (CM field, $(2\omega_E-1)^2=-d<0$) and $\overline{\omega_E}=1-\omega_E\in\Z[\omega_E]$, fixed the unquantified complex fibre $H_s\to H_\iota$ along $\iota\colon\cO_M\hookrightarrow\C$, and supplied the missing descent from Weil-pairing adjointness on $A_\C\times_\C A_\C$ to $D_2(\mathcal L;\alpha(z)\circ p_1,p_2)\cong D_2(\mathcal L;p_1,\alpha(\bar z)\circ p_2)$ on $A\times_{\cO_M}A$ via rigidified $\mathrm{Pic}^0$ / dual abelian scheme $A^\vee/\cO_M$ (`A.9.7`~(a)(ii),(e)).
   - Displayed the biadditivity + symmetry + adjointness expansion giving $D_2(\mathcal L';y_1,y_2)\cong D_2(\mathcal L;y_1,y_2)$ functorially, explicitly deduced rigidification, symmetry, primitivity, transfer of adjointness from $\mathcal L$ to $\mathcal L'$, $(\mathcal L')^{\otimes2}\cong\mathcal L^{\otimes2}$ (via $[2]^*\mathcal M\cong\mathcal M^{\otimes4}$), trivial kernel of $\lambda_{\mathcal L'}=\lambda_{\mathcal L}$, preservation of `(2)` (with existence via `R12`~(iii)) and `(3)`, and preservation of `(1)` via $\C$-linear equivalence of uniformisations of $A_\C(\C)$.
3. **`P5.S1.R20` proof `(a)` (minor `\LeanRef` precision)**:
   - Separated $d_K=-d$ (formalized as `\LeanRef{GlobalTheory.discr\_eq\_neg\_of\_sq\_eq}`) from $\rd_K=\sqrt d$ (formalized as `\LeanRef{GlobalTheory.rootDiscr\_eq\_sqrt}`) so each `\LeanRef` matches its exact Lean statement.
4. **`P5.S1.R19` proof `(ii)` (minor)**:
   - Replaced the bare `\LeanRef` citation of `mem_imI_iff` with "the fractional-ideal criterion of its proof (formalized as `\LeanRef{...mem\_imI\_iff}`)", noted $y\in\ell_\tau(M)\implies y\in\ell_\tau(M\cdot M_0)$ and $c_\tau\sigma_\tau(\bar\alpha)\in\cO_{M_0}\cap M\subseteq\cO_M\implies c_\tau\in\ell_\tau(M)$, and added `\sloppy` to the proof environment to avoid an overfull line on the long `\LeanRef`.
5. **No statement changes and no Ledger remarks added**: All 5 numbered statements remain unchanged and match Lean verbatim; all transitive cones are modest and completely accounted for by `P5_S1_a`, earlier sections, and Appendix~A.

### Post-Repair Build & Verification (`P5_S1_b_rev2`)

- Command: `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S1_b.tex" --name P5_S1_b_rev2`
- Status: **OK**, **8 pages**, **0** undefined control sequences, **0** multiply defined labels, **0** `"Missing character"` lines, **0** overfull `\hbox` > 10pt (max 8.07pt), **0** internal undefined references (50 occurrences of 19 external labels, all verified present in `label_index.tsv`), **0** non-ASCII characters.
- Declaration check (`rhq.py sig`): all **51** unique Lean declarations (41 in `\Lean`, 10 unique across 11 `\LeanRef` occurrences) resolve with **0** missing names.
