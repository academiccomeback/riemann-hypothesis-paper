# Evidence for chunk P6_S6_h (unit P6.S6.R45, Corollary "Bessel identity")

Output: `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_h.tex`, label `res:P6.S6.R45`, origin [F].

## 1. Lean declarations read

| declaration | file:lines | status |
|---|---|---|
| `Formalism.L2.SG.JoinSI.adm13_of_colJoin` (first root) | FlagStabilizerTensors/AdmissibleOfTransported.lean:150-154 | PROOF-READ (one-line term: `besselId_of_joins … (kerJoinS_of_joinAt2 hM J hF) hB hon`) |
| `Formalism.L2.SG.JoinSI.kerJoinS_of_joinAt2` | same file:145-148 | PROOF-READ (projects the fields of `JoinAt`) |
| `Formalism.L2.SG.JoinSI.kernelJoin_of_multiplicity` | same file:27-130 | PROOF-READ, all 104 lines (Steps 1-3 of the printed proof) |
| `Formalism.L2.SG.JoinSI.exists_conj_op` | FlagStabilizerTensors/JoinSI.lean:71-89 | PROOF-READ (Step 1) |
| `Formalism.L2.SG.JoinSI.{cjv, cjv_cjv, cjv_add, cjv_smul, cjv_single, ChainTieT, RowTieT, ColNormT, PairTieT}` | JoinSI.lean:34-69 | PROOF-READ / definitions read |
| `Formalism.L2.SG.JoinSI.JoinAt` (structure) | JoinSI.lean:284-310 | STATEMENT-READ in full (fields m, cφ, cF, eR, twist, chainTie, v0Surjective, rowTie, colNorm, pairTie) |
| `Formalism.L2.SG.KerSideCut.{GoodPartHasComplexCoordinates, perColL, perColL_apply}` | RootLatticeThresholds/KerSideCut.lean:45-75 | PROOF-READ |
| `Formalism.L2.SG.KerJoinS.{KerJoinS, ColJoinS, colS, besS_conc, besselId_of_joins, exists_Q_iota}` | FlagStabilizerTensors/KerJoinS.lean (whole file, 150 lines) | PROOF-READ (Step 4) |
| `Formalism.MainNotions.LocalQuadraticParts.adm13` | SharpRestriction/Divisibility/LocalQuadraticParts.lean:330-332 | STATEMENT-READ (definition) |
| `Formalism.MainNotions.BesselId`, `Formalism.MainNotions.LinkDIV_at` | SharpRestriction/GlobalTheoremInputs.lean:65-90 | STATEMENT-READ (definitions) |
| `Formalism.BasicNotions.D7.besS`, `D7.BuRational` | LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean:353-365 | STATEMENT-READ (definitions) |
| `Formalism.BasicNotions.D7` fields `eMu`, `perCol_base_eq_PtilCol`, `s`, `s_Cu`, `sEE`, `Bu_linL/R` | same file:165-307 | STATEMENT-READ |
| `Formalism.BasicNotions.Rows.Data` (fields EE, Amb, eOp, Mu, perCol, Bu), `Data.iota`, `V0`, `Usp`, `Qsp` | LocalRingCardinality/DataRows.lean:36-195 | STATEMENT-READ |
| `Formalism.BasicNotions.Rows.Data.{iotaQ, iotaQ_inj, sec, sec_iota}`, `Rows.BuDefQ` | LocalRingCardinality/DataBu.lean:8-33 | PROOF-READ |
| `Formalism.BasicNotions.PeriodMap`, `PeriodMap.Ptil`, `PtilCol` | LocalRingCardinality/DataKernels.lean:163-196 | STATEMENT-READ (bilinearity of `per_{u,μ0}`) |
| `Formalism.IndefR.Cx.CxData.{MIstar2, MIUnit2}` | IndefiniteReal/IsometricPeriodsOfUnitHypotheses.lean:21-28 | STATEMENT-READ |
| `Formalism.IndefR.Cx.CxData.{MIDat, MIid, AuNZ}`, `cpt_single`, `bil_expand` | IndefiniteReal/IsometricPeriodsOfHypotheses.lean:52-103 | STATEMENT-READ (MIDat etc.), PROOF-READ (`cpt_single`, `bil_expand`) |
| `Formalism.IndefR.Cx.CxData` (structure), `cpt` | IndefiniteReal/PartsOrth.lean:18,55-113 | STATEMENT-READ |
| `Formalism.IndefR.Cx.DefCols`, `SPer` | IndefiniteForms/IndefSide.lean:112-178 | STATEMENT-READ |
| `Formalism.IndefR.Links.cj`, `cj_cj` | IndefiniteReal/LinksDefs.lean:23-27 | PROOF-READ |
| `Formalism.L2.SG.PackageTie2.FinX` (structure) | FlagStabilizerTensors/ParametersTermRelations.lean:170-185 | STATEMENT-READ |
| `Formalism.L2.SG.PackageTie2.{SIso, sOf, puL, puC, ColT}` | same file:38-316 | STATEMENT-READ |
| `Formalism.L2.SG.RowDict.{conjL, GoodOp, goodSub, EEC, conjHH, L2X}` | FlagStabilizerTensors/RowDict.lean:20-120 | STATEMENT-READ |
| `Formalism.L2.SG.ColDict.{colDictL, Transport}`, `PoincareInHH.PoincareSetting.{PuFun, Pu}` | ColDict.lean:57-125; PoincareInHH.lean:185-219 | STATEMENT-READ |
| `Formalism.DivisionValues.fnorm`, `HermitianLatticesTheory.cnorm` | HeightBoundExactNorms.lean:15; StatementMaj.lean:33 | STATEMENT-READ |
| `Formalism.L2.DIV.linkDIV_at_words`, `Formalism.L2.DIV.RatFullPt.buRational_of` | RecBridge.lean:327-339; BuRationalOf.lean:26-51 | STATEMENT-READ / proof skimmed (only to locate where `BuRational` is proved and conjoined) |

Census entry `audit_C12#C12-R49` read (Evidence SR there; the proof is now PROOF-READ).

Every step of the printed proof follows the Lean proof: Step 1 = `exists_conj_op` + `hV1n`; Step 2 = `U1`, `hU1`, `hU1n`; Step 3 = `B1`, `B2`, `hbas`, `hall` and the final rewriting of `kernelJoin_of_multiplicity`; Step 4 (a) = `exists_Q_iota`; (b) = `hB`, `sec_iota`; (c) = `hCol`, KerJoinS; (d) = `hRow`, `besS_conc` (`I.Pu_eq`, `inner_map_map`). The only places where the text says more than the Lean term: the bilinearity of `per_{u,μ0}` is justified from (P8) of P3.S4.R02 and P3.S4.R01c (Lean: `perColL` is a composite of linear maps, `perColL_apply`); linear isometry of a finite-dimensional space is onto (Lean: `toLinearIsometryEquiv rfl`).

## 2. Disagreements between sketch, roots and Lean

1. **First root versus the unit statement.** The sketch states `BesselId D` = `D.BuRational ∧ adm13 D`. The first root `adm13_of_colJoin` concludes only `adm13 D` (the isometry clause). No root of this unit proves `D.BuRational`; it is proved by `Formalism.L2.DIV.RatFullPt.buRational_of` (unit P13.S6.R05) and conjoined with `adm13` in `Formalism.L2.DIV.linkDIV_at_words` (Part XIII). Following Lean, the printed corollary proves the identity (`adm13`) under the hypotheses of the first root, and derives (DIV4) = `BesselId` only under the extra hypothesis (B_Q) (P3.S4.R15), which is the definition of `BesselId` as a conjunction.
2. **Mis-resolved Lean roots.** Three roots of the unit name unrelated declarations with the same short name: `PositivityTheory.ThKR.JoinAt` (a statement about theta subspaces), `Formalism.MainNotions.N.KDim.FinX` (finite cohomology), `PositivityTheory.Rg.BcB.F.FX.Bo.SIso` (submodule isomorphism). The declarations actually used by `adm13_of_colJoin` are `Formalism.L2.SG.JoinSI.JoinAt`, `Formalism.L2.SG.PackageTie2.FinX`, `Formalism.L2.SG.PackageTie2.SIso`; the \Lean line prints the correct names. `D.BuRational` of the note is `Formalism.BasicNotions.D7.BuRational`.
3. **Weakened hypotheses (printed statement is stronger than Lean's).** Only the following components of the Lean hypotheses are used, and only these are assumed in (II): of `FinX` only `inHH` and `puLin` (Poincaré series lie in HH and are linear; they define `puC`) and the types they create; of `SIso D.s (sOf hF)` only `eHH`, `eCu` (as linear maps) and `Pu_eq`; of the good operator `G` only that `conjHH` lands in `HHX` (`\overline{j(F)} ∈ HH_X`); of the transport datum `Tr` only that `colDictL` is a linear map; of `MIstar2` the clauses (T1), (T2), (T4) at the base tuple, (T3) `ζ(u,μ0)=1`, (T5) `a_u ≠ 0` (the unit clause on ζ at twisted places is unused). The formal hypotheses imply the printed ones, so the printed corollary contains the formal statement. Recorded in the Remark after the proof (no Lean names there).
4. Sketch says `B_u(φ,F) = a · besS_u(Uφ,VF)`: confirmed. The final isometry is `U.trans W` = $W_u\circ U^\circ_u$, where $W_u$ comes from (H3) (`ColJoinS`).

## 3. Results used that are not in the unit's deps (deps = P6.S6.R44 only)

- P3.S4.R02 (the point: $\mathsf E$, $\mathsf C_u$, $\epsilon_u$, $\operatorname{per}_{u,\mu_0}$, $\mathcal B_u$, (P8)); P3.S4.R01c (period map: bilinearity of $\widetilde P_{\rm col}$, $\operatorname{col}$); P3.S4.R01e (X3) (Bessel datum $\mathsf H$, $\mathsf C^S_u$, $P_u$, $\omega_u$, $s_{\mathsf E}$); P3.S4.R15 ($U_{\mu_0}$, $Q_{\mu_0}$, $\operatorname{sec}_{\mu_0}$, (B), (B_Q), injectivity of $\iota_{\mu_0}$ on $Q_{\mu_0}$ and $\operatorname{sec}(\iota q)=q$); P3.S4.R18 ((DIV4)); P6.S6.R43a, P6.S6.R43b, P6.S6.R43f (Hida setting, column spaces, Poincaré series) used for notation only. All precede P6.S6.R45 in the order.
- Dependency edges to add (dot notation, missed by the index): `adm13_of_colJoin` → `besselId_of_joins`, `kernelJoin_of_multiplicity`, `exists_conj_op`, `exists_Q_iota`, `besS_conc`, `Rows.Data.sec_iota`.

## 4. STATEMENT PASS (Ready C)

| Lean predicate / object | meaning in the printed statement |
|---|---|
| `adm13 D` | \eqref{eq:P6S6R45-main}: ∃ linear isometry $V$ of $\mathsf E$ onto itself, ∀u ∃ $\alpha_u\ne0$, ∃ linear isometry $U_u$ of $\mathsf C_u$ onto itself: $\mathcal B_u(\varphi,F)=\alpha_u\beta_u(U_u\varphi,VF)$ |
| `D.besS u φ F` | $\beta_u(\varphi,F)=\langle s_{\mathsf E}F,P_u(\omega_u^{-1}\epsilon_u\varphi)\rangle_{\mathsf H}$ (`D.s.Pu`, `D.s_Cu`=$\omega_u$, `D.eMu`=$\epsilon_u$, `D.sEE`=$s_{\mathsf E}$) |
| `BesselId D`, 4th conjunct of `LinkDIV_at` | (DIV4) of P3.S4.R18 = (B_Q) ∧ \eqref{eq:P6S6R45-main} |
| `D.BuRational` | (B_Q) of P3.S4.R15 |
| `Rows.BuDefQ D.what₂` | (B) of P3.S4.R15 |
| `hon : (V0 μ0).map (iota μ0) = ⊤` | $\iota_{\mu_0}(V_0(\mu_0))=\mathsf E$ |
| `P.MIstar2 eV sEE` | twisted period identity of P6.S6.R44 for the indefinite datum (I); clauses used: (T1)-(T5) |
| `JoinAt` fields `m`, `cφ`, `cF`, `eR`, `s`, `σ` | $u\mapsto\hat u$, $c_\varphi(u)$, $c_F$, $e_{\mathsf E}$, sign $\mathfrak c$ (`cj s`), $\sigma'$ |
| `twist` | $\sigma_{v_0}=\mathfrak c\circ\sigma'$ |
| `chainTie` (`ChainTieT`) | (J1) |
| `v0Surjective` (`GoodPartHasComplexCoordinates`) | (J2) |
| `rowTie` (`RowTieT`) | (J3) |
| `colNorm` (`ColNormT`, `fnorm`=$\lvert X^{-1}\cdot\rvert$) | (J4) |
| `pairTie` (`PairTieT`) | (J5) |
| `FinX Y` | Poincaré series in $\mathrm{HH}_{\mathscr X}$, linear in $T$ (only `inHH`, `puLin` used) |
| `SIso D.s (sOf hF)` | $e_{\mathsf H}$, $e_u$, (H1) (fields `eHH`, `eCu`, `Pu_eq`; others unused) |
| `hRow : I.eHH (D.sEE F) = conjHH X G (j hF F)` | (H2) |
| `hCol : ColJoinS hF I Tr` (`colS`) | (H3) |
| `j : FinX Y → (EE ≃ₗᵢ EEC X G)`, `conjHH` | linear isometry $j\colon\mathsf E\to L^2_{\mathscr X}$ with $\overline{j(F)}\in\mathrm{HH}_{\mathscr X}$ |
| `colDictL X (Tr u) hK` | linear map $\mathrm{dict}_u\colon C^{\mathscr X}_u\to\mathfrak F_0(u)$ |
| `PuFun`, `puC hF u` | $P^{\mathscr X}_u$ |
| `L2X X`, `HHX X` | $L^2_{\mathscr X}$, $\mathrm{HH}_{\mathscr X}$ |
| `CxData` components `EE`, `EEl true`, `Θ`, `jR`, `Dc.Mem`, `Dc.a`, `Dc.Xc`, `Dc.Pt`, `Sp.HH`, `Sp.Pu`, `Bs.v0`, `Bs.μ0`, `Df1.nV` | $\mathrm{EE}$, $\mathrm{EE}^{(1)}$, $\Theta_\tau$, $j^R_\tau$, $\mathrm{Mem}$, $\mathsf a_{u'}$, $X^c_{u'}(v_0)$, $\mathrm{Pt}_{u',\tau}$, $\mathrm{HH}$, $\mathrm{Pu}_{u'}$, $v_0$, $\tau_0$, $\mathsf n_\tau$ (notation of P14.S4.D07/O05, to be harmonised with the writer of P6.S6.R44) |

No Lean identifier remains in the printed statement.

## 5. Notation proposed to the editors (local to this unit)

$\beta_u$ (Bessel form), sign $\mathfrak c$ and $z^{\mathfrak c}$, $\sigma'$, $\hat u$, $c_\varphi(u)$, $c_F$, $e_{\mathsf E}$ (as in P14.S4.O05), $\mathscr X$-subscripts for the Hida side ($L^2_{\mathscr X}$, $\mathrm{HH}_{\mathscr X}$, $C^{\mathscr X}_u$, $P^{\mathscr X}_u$, $\mathrm{dict}_u$), $e_{\mathsf H}$, $e_u$, $W_u$, sans-serif $\mathsf K$, $\mathsf a_{u'}$, $\mathsf n_\tau$ (to avoid the fixed letters $K$, $a$, $n$), scalars $\alpha_u$, $\alpha'_{u'}$ (instead of $a_u$, since $a$ is a fixed letter; (DIV4) in the blueprint writes $a_u$).

## 6. Ledger

None: every step is reconstructed and PROOF-READ.

## 7. Build

`build_section.py … --name P6_S6_h`: OK, **5 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 18 undefined references (all to results of other chunks, expected).

## REVIEW RESPONSES (referee pass, chunk P6_S6_h)

Review file: `E:/Riemann Hypothesis/paper/tex/reviews/P6_S6_h.review.md`. Notation of sections 4 and 5 above is superseded: $\omega_u\to\kappa_u$ (as in P3.S4.R01e (X3)), $\beta_u\to\mathrm{bes}_u$ (P3.S4.R02, derived notation), scalar of (J5) $\kappa_u\to\varpi_u$, $c_\varphi(u)\to c^{\mathrm{col}}_u$, $c_F\to c^{\mathrm{top}}$, (T1)-(T5) $\to$ (T1)-(T3) plus $\alpha'_{u'}\ne0$ in (I).

1. [major] Frames assumed in $\GL$ (Lean `DefCols.Xc` arbitrary; `fnorm` uses Mathlib's inverse, $0$ for singular matrices): fixed. (I) now takes $X^c_{u'}(v_0)\in M_{\mathsf a_{u'}}(\C)$; the preamble states the convention "$X^{-1}$ = inverse if invertible, zero matrix otherwise"; the proof never used invertibility (re-checked against `hU1n`, `ColNormT`, `MIUnit2`); the Remark notes the convention.
2. [major] (I) relied on undefined objects (complex data with a face function, the twisted period identity for general data, defined only in Part XIV): fixed. (I) is now self-contained: number field, embedding, $\mathrm{EE}\supseteq\mathrm{EE}^{(1)}$, $e^V_{\tau_0}$, $j^R_{\tau_0}$, $\Theta_{\tau_0}$ with domains $\mathrm{FR}_{\tau_0}$, $\mathrm{FC}_{\tau_0}$, $\mathrm{Mem}$, $\mathsf a_{u'}$, matrices, $\mathrm{Pt}$, the inner product space $\mathrm{HH}$, $\mathrm{Pu}_{u'}$, $s$, and the identities (T1) = `MIUnit2`.1, (T2) = `MIUnit2`.2.1, (T3) = `MIid` at $\mu_0$ with `MIUnit2`.2.2.2 ($\zeta=1$), $\alpha'\ne0$ = `AuNZ` (STATEMENT-READ). The correspondence with clauses (1)-(6) of P6.S6.R44 is in the Remark.
3. [minor] $\omega_u$/$\kappa_u$/$\beta_u$ clash with (X3) and the derived $\mathrm{bes}_u$: fixed (renamed as above; (DIV4) now literally the conjunction).
4. [minor] $\mathfrak F_0(u)\to\mathscr F_0(u)$: fixed.
5. [minor] (II): "satisfying the level conditions" added; the Poincaré-series clause is stated as an assumption (the conclusions of P6.S6.R43f: absolute convergence, square integrability, class in $\mathrm{HH}_{\mathscr X}$, linearity = `FinX.inHH`, `FinX.puLin`), with right transversals (`IsReps` = `IsRightTransversal`, read).
6. [minor] Parenthetical with $\mathcal M_u$, $\mathcal E$ in the last paragraph: removed.
7. [minor] Remark: rewritten (dict used only through (H3), (J5); $j$ onto the conjugated good subspace `EEC` in Lean; (B$_\Q$) "not among the conclusions" instead of an unproved non-implication; mapping of (I) to R44's clauses).
8. [minor] Letters: $c^{\mathrm{col}}_u$, $c^{\mathrm{top}}$, basis vectors $\mathbf e_i$, dimensions $\mathsf a$, $\mathsf n$, matrix $U'$ (no reuse of $\varphi$, $F$, $e$, $A$, $M$): fixed.
9. [minor] $\mathcal B_u$, $\operatorname{per}_{u,\mu_0}$ now cited to P3.S4.R01b (R7): fixed.
10. [minor] Bilinearity of $B_1$: one display, no reuse of $\varphi$, $F$ with other types: fixed.

Build after repair: `build_section.py … --name P6_S6_h`: OK, 5 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 19 undefined references (all to other chunks; one more than before because P3.S4.R01b is now cited).
