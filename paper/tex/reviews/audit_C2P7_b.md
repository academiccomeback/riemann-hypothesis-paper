# Statement audit C2P7_b (2 Dec 2026)

Files: `sections/P7_S5_e.tex`, `P7_S5_f.tex`, `P7_S6_b.tex`, `P7_S6_c.tex`. Scope: the 45 results listed in the brief.
Originals copied to `build/scratch_audit_C2P7_b/orig/`. Lean source of truth: `lean-archive/lean/src` via `rhq.py` / `rhx.py`.
Every first Lean root named on a `\Lean` line exists (the first name of `res:P7.S5.R20.L1` carries the annotation "(lines 21--23)"; the name `GlobalTheory.Svd.servH_row_of_artin` exists, and the lemma is the content of lines 21--24 of its proof).

Totals: 45 audited; 34 EXACT, 9 DEVIATION, 2 WRONG, 0 NOT CHECKED (sub-items left unexpanded are listed per result). 11 statements changed. Proof ledgers added: `res:P7.S5.R19.L13.ledger`, `res:P7.S5.R19.L15.ledger`, `res:P7.S5.R19.L17.ledger`.

Builds (`build_section.py ... --name <key>_audit`): `P7_S5_e_audit` OK 45 pp, 0 undefined control sequences, 0 overfull > 10pt; `P7_S5_f_audit` OK 25 pp, 0 undefined control sequences (1 overfull 18pt, in the proof of L10, not touched); `P7_S6_c_audit` OK 24 pp, 0 undefined control sequences (1 overfull 14pt, pre-existing). `P7_S6_b.tex` unchanged.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P7.S5.R19.D2 | Formalism.L2.Ker.KerEntTied | WRONG | (c): $\xi^{\rm mov}_j$ was defined from an undefined $\xi_j$ and with the frame changes inverted ($\mathrm{trG}_{j+1}\circ h\circ\mathrm{trG}_j^{-1}$ instead of $\mathrm{trG}_{j+1}^{-1}\circ h\circ\mathrm{trG}_j$); $\mathrm{sc}_0,\mathrm{sc}_G$ used inverses and negative powers of quantities that may vanish (Lean: $0^{-1}=0$), silently. (b): frame/class bijection said "compatible with $e_0(u,\mu)$" (Lean: with the level-zero transport $\epsilon^0_{u,\mu}$); positions of step charts equal to the gate-tie positions, not to the level-zero datum; $B$-components equal among the charts of one step, not to level zero. | Defined $\beta_i,\mathrm{pt}_i$, the adelic datum read on the charts $\xi_j$, and $\xi^{\rm mov}_j$ as in Lean; added the $0^{-1}:=0$ convention; corrected the bijection clause and the position/$B$ clause of (b). |
| res:P7.S5.R19.L13 | GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms | WRONG | "chain-chart input" was never defined (a loose description listing properties not in the Lean record and omitting most of its fields), so (b) had an ill-defined hypothesis; $\mathfrak k$ was "the kernel of Step 2 of" the later proof of L2; (b) was stated only for that kernel. | Defined chain-chart input by the fields of `GlobalTheory.Port.JIn`; described $\mathfrak k$ by the Lean hypotheses (`StdKer`, `StdRd`, pin condition); stated (b) for every tied kernel entry (Lean generality). Ledger added. |
| res:P7.S5.R19.L2 | GlobalTheory.Svd.jointsAt_all_std | EXACT | — | none |
| res:P7.S5.R19.L14 | GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel | EXACT | `UnderTie` (pins, tie) → `AdLawAt` (13 fields read, rat, lev, away, loc, supp, int, mu_read, mu_cls, mu_mul, mu_alg, mu_unr, mu_rat) | none |
| res:P7.S5.R19.L5 | GlobalTheory.T.jointData_at_p_and_adelicDatum_nonempty | EXACT | Matches `Joint.At` field by field; stated at sites (Lean: any label), the setting of D2 (c). | none |
| res:P7.S5.R19.L15 | GlobalTheory.T.kernelSite_latticeTuplePairs_admissible | DEVIATION | (b) assumed (Dict), (Pos), (Pair); Lean `kernelSite_seriesScalar_pow_integral`: (Dict) ⇒ (Scal). | (b): "If (Dict) holds, then (Scal) holds". Ledger. |
| res:P7.S5.R19.L16 | GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames | DEVIATION | Assumed (Dict), (Pos), (Pair); Lean: (Dict) ⇒ (Move). | Hypothesis reduced to (Dict); proof uses only (Dict). |
| res:P7.S5.R19.L17 | GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p | DEVIATION | Same; Lean: (Dict) ⇒ (Away). | Hypothesis reduced to (Dict). Ledger (proof uses (Pos)). |
| res:P7.S5.R19.L18 | GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw | EXACT | Pair → Pos → Move → Away → Law ∧ `LawInLt` ∧ `XiIn` (`KapLawLt`, `StabLawLt`, `XiEx`/`IsXi` unfolded) | none |
| res:P7.S5.R19.L19 | GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m | EXACT | Dict → Pair → Pos → Law → ∀ j<m, Del j (`KernelDifferenceAtLevel`) | none |
| res:P7.S5.R19.L6 | GlobalTheory.T.latticeTuple_joint_dictionary | EXACT | (1)–(7) match `joint_dict`, the AllSites roots, `allSites_k1_…`, `place_extends_to_iso` and the (Ties) assembly in `admissible_at_each_site` | none |
| res:P7.S5.R19.L20 | Formalism.L2.KerInert.KGLt.first_kernel_law_global_small | EXACT | `[Fact CM2]` section variable; hypotheses = `CurveIn` + (K1) components; conclusion adm2 ∧ adm2b ∧ adm3. Note: "$S(\mathfrak k)$" there denotes an arbitrary finite set of primes. | none |
| res:P7.S5.R19.L21 | Formalism.L2.KerInert.admissible_second_inert | EXACT | Conjunction of eight Lean results; `admissible_general_of_kernel_law`, `admissible_place_of_kernel_law`, `admissible_entries_of_kernel_law` show each applies under the (AE2) premises without (CM2). | none |
| res:P7.S5.R19.L22 | Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible | DEVIATION | Lean holds for `pendT` with an arbitrary series family `F`; printed only for the theta series of (AE2). | Stated for an arbitrary family of power series (proof unchanged). |
| res:P7.S5.R19.L11 | GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication | EXACT | CM2 → AdmAtEnt2; (CM2) matches `CM2` (`HasCMBy`, `IsGoodModel` = conclusion of P7.S2.R04) | none |
| res:P7.S5.R19.L23 | GlobalTheory.T.lowAt_of_placeCofactorValuationLowerBound | DEVIATION | Printed statement is the composite of `lowBound_of_series_bound_one_place` (third Lean name) with the first root, not the first root (whose hypothesis is `IsPlaceCofactorValuationLowerBound`). True; row-length clause checked against `nu` (zero beyond $\mathsf N_{i+1}$). | Added a sentence naming the composite and the first root's intermediate hypothesis. |
| res:P7.S5.R19.L24 | GlobalTheory.T.exists_letterCoordinates_series_onePlace_alt | EXACT | Lean has $\exp(-\sum b)$; printed $b_v$ is $-b$, admissible as well (B1–B4 stable under negation, B4 via inverse of a 1-unit). `BeProp` = (A2c). | none |
| res:P7.S5.R19.L12 | GlobalTheory.T.local_model_bound_place_over_second_embedding | EXACT | Stronger: omits `OrbitLetterBoundsAll 11 1`, a Lean theorem (`split_bound_eleven_one`); `CLarge 11 1` = $K_{dl1}\ge2$, $K_{dl2}\ge0$, $c_6\ge11$, $c_{\rm dig}\ge3$. | none |
| res:P7.S5.R20.D1 | Formalism.L2.KerInert.IntInert | EXACT | (a)–(c) match `IsModel`, `IsWq`, `atLogV`, `IntS`, `IntSome`, `IsConjP`, `IsLocONB`, `IntFirst`, `IntInert`; (d) matches `CurveDict`, `CurveAt`, `DictInt` clause by clause (leaves `NormRel`, `thetaS`, `IsLawOfLog`, `beOf` read by name). | none |
| res:P7.S5.R20.L5 | Formalism.L2.KerInert.intInert_of | EXACT | Stronger composite: 4 hypotheses instead of 11; the others are Lean theorems discharged in the proof (as the note says). | none |
| res:P7.S5.R20.L6 | GlobalTheory.CurveDictionary.curveDict_of_cm | EXACT | Stronger: Lean also assumes CM3, CM4, both Lean theorems (`cm3`, `cm4`). | none |
| res:P7.S5.R20.L7 | Formalism.L2.KerInert.AlgP.algebraic_fact_kernels | EXACT | `AlgFact` = (I-c) | none |
| res:P7.S5.R20.L8 | Formalism.L2.KerInert.locInv_of | EXACT | Composite with `unit_substitution_local` (`[Fact CM2]`) | none |
| res:P7.S5.R20.L9 | Formalism.L2.KerInert.oneCopyLoc_of_isom | EXACT | `[Fact CM2]`; `IsomONB`, `AlgZero` are Lean theorems | none |
| res:P7.S5.R20.L10 | Formalism.L2.PairingIndexBounds.Eq.SqG.eulerProduct_eq_of_curve_ideal | EXACT | `Base.EqP` = `eq22`; first clause via `pull` = (I-d) with $\overline{\tau(\gamma')}^{\top}z_\tau\tau(\gamma)$ | none |
| res:P7.S5.R20.L1 | GlobalTheory.Svd.servH_row_of_artin (lines 21--23) | DEVIATION | (2) claimed P6.S2.R08 (iii) in full, including that the functions are entire; the Lean input `AlgTAll` (`Base.AlgT`) asserts only that the Taylor coefficients (iterated derivatives at 0 over factorials) are algebraic. Rest matches lines 21–24 (`cmGoodModel_of_…`, `torsionTaylorAlgebraic_latticeExists_of_cm`, `intInert_of_…`, `inert_theta_admissibility_of_…`, `exists_genusOne_formal_iso_of_…`). | (2) restated as the algebraicity of the Taylor coefficients, entireness excluded. |
| res:P7.S5.R20.L4 | GlobalTheory.ShapeUniform.long_at | EXACT | (J0) matches `DV.nuRow`; (J2)–(J7) match `long_at`, `block_at`, `top_rows_at`, `cap_fill_at` (printed (J6) bound $3S_c$ is stronger than Lean's $4S_c$, proved from `row_le`, `u_bounds_off`), `al_le_rowLen_sub` | none |
| res:P7.S5.R20.L2 | GlobalTheory.ShapeUniform.shape_uniform | EXACT | explicit $x_\sharp$ = Lean's `max x0 (3^(5/ε))`; (Sh1)–(Sh10) = `Shape` fields | none |
| res:P7.S5.R20.L3 | GlobalTheory.PdvTie.at_of_stdTie | EXACT | (St1)–(St9) = `StdAt` | none |
| res:P7.S5.R20 | GlobalTheory.Svd.servH_row_of_artin | EXACT | (ii) = root; (i) via `rowAt_of_stdTie` (family constants `fixed`); (iii) = `hServ_of_linkR` (`SelectionServed`: `twU` = `RowTwU`, `pdv` = kernel conditions, threshold `x1`) | none |
| res:P7.S6.R12.L1 | GlobalTheory.LvT.levelChainSharpColumnValuation_of_stability | EXACT | Stronger: the Lean proof uses only (F1), (F3) of `FormsStable` and the first clause of `WtBounds` | none |
| res:P7.S6.R12.L2 | GlobalTheory.LvT.TwSharp.tupleChainSharpColumnValuation_of_twisted | EXACT | Stronger (arbitrary second chain; `exponent_eq` is for any two chains, (a) = `nlam_map`) | none |
| res:P7.S6.R12.L4 | GlobalTheory.LvT.TrueStep0.uop_mem | EXACT | (a) no `I.Ok`; (b) `uop_eCls0`, `nm_eCls0` with `I.Ok` | none |
| res:P7.S6.R12.L5 | GlobalTheory.MomTop.jetMoments | EXACT | `JetMoments`, `AnaOk`, `MomAt` | none |
| res:P7.S6.R12.L6 | GlobalTheory.T.fivePointLaws_trueChains | EXACT | `KerEq`, `KerDil`, `KerUK`, `KerBar`, `KerP` unfolded (`Split`, `Sees` read by name) | none |
| res:P7.S6.R12.L7 | GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain | EXACT | Stronger: (C), (U) are proved in the Lean proof; `WtSigns` = (W) ∧ $s^{\rm div}\ge0$ | none |
| res:P7.S6.R12.L3 | GlobalTheory.LvT.Built.TrueCols.trueColumns_chain_last_step_sharp_bound | EXACT | (vi) = root; `SignLaw`; (i)–(v) via `own_eq`, `stabUnit_of_chainIn`, `wtSigns_assemble_iff`, `fivePointLaws_trueChains`, `step0Tie_trueCols` | none |
| res:P7.S6.R12 | GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns | EXACT | (c) = `OverCols` → `Row … LevelPrimeColumnValuationsClosed` (`W3`); (b) for all tuples with equality is stronger than `TwistedColumnBoundAtT`/`ColGeTw`/`VGe` | none |
| rem:P7.S6.R12.cmp | (remark) | EXACT | claims (1)–(5) checked against `TwistedColumnBoundAtT`, `WtBounds`, `FormsStable`, `nlam_map` | none |
| res:P7.S6.R15.L4 | Formalism.MainNotions.product_first_zeroth_parts.Pt_loc | EXACT | Stronger: uses only `Pt_eq`, `lat_co`, `pt_co` (one direction) and the first half of `IsBr` (`blk_IntSpan`); (b) `PRat_of`, `Pt_integral`; (c) `cplx_of_place` | none |
| res:P7.S6.R15.L9 | Formalism.L2.GlobalTheoryTheory.Br.class_injective_holds | EXACT | `ClassMapInjective`, `StabiliserMapBijective` | none |
| res:P7.S6.R15.L10 | Formalism.L2.GlobalTheoryTheory.Br.forms_extend_holds | DEVIATION | Hypothesis "lower-map tie" was defined only in the later Ledger remark (forward reference). Lean `LowerMapTieS` has the antecedent `IsUnit (bZ …).det`, true for tied symmetric forms (`bZ_isUnitS`). | Lower-map tie defined in the statement. |
| res:P7.S6.R15.L11 | Formalism.L2.GlobalTheoryTheory.Br.norm_bound_holds | DEVIATION | Same forward reference; content matches `NormBoundAtInfinity` (`BeOnTie`; $\mathrm{Pt}^{\LL}$ unique since $\mathrm{emb}_{\rm pt}$ injective). | Reference changed to L10. |
| res:P7.S6.R15.L12 | GlobalTheory.RedPt0Pend.exists_integralPendingObject_symmetricFormsLevel | DEVIATION | Same forward reference; conclusion weaker than Lean (`∃ P : Pend, ArchimedeanSignatureMatching P`). | Reference changed to L10; parenthesis recording the stronger Lean conclusion. |
| res:P7.S6.R15 | GlobalTheory.T.period_entries_tie_and_level_valuations_at_built | EXACT | (viii) = root (`Lg1`); (i) = `Conclusion6`; (ii) `TwistedPointIntegral`, (iii) `PeriodClassSumWeyl`, (iv) `TwistedPeriodAdmissible` (printed forms stronger, as rem:P7.S6.R15.cmp (2) records); (5) `RealPlaceSecondLayerConditions`/`ChiFin0` (no $x>x_{\mathfrak F}$, as noted) | none |

## Details for DEVIATION and WRONG

### res:P7.S5.R19.D2 — WRONG
Lean (`JointCmpEmbeddingY.lean:116-122`, `NatCastMemOfPlace.lean:42-52`, `KerTh.lean:22-25`, `FiniteSumNonzeroLargeDepth.lean:641`):
```
def Joint.xi0 (Xi) j La La' z := if h : j+1 ≤ m ∧ … then Xi j h.1 (J.chart j La) (J.chart (j+1) La') (J.pt j La) (J.pt (j+1) La')
    (homRe … (inFr (trG j La).symm (trG (j+1) La').symm z)) else 0
def xiM j La La' := movD (Ξ₀ j La La') (fd.trG j La) (fd.trG (j+1) La')
def movD Φ g g' := fun x => Φ (inFr g g' x)          def inFr f f' x := f'.symm ∘ₗ x ∘ₗ f
def scalG … := muT (j+1) (dt (j+1) La') * (muT (j+1) (dt j La))⁻¹ * (chiFac …)⁻¹ * χ(…)^(-(j(t+1)/2)) * χ(…)^((j+1)(t+1)/2)
```
So $\Xi_0(z)=\Xi(\dots)(\mathrm{trG}_{j+1}\,z\,\mathrm{trG}_j^{-1})$ and $\xi^{\rm mov}(h)=\Xi_0(\mathrm{trG}_{j+1}^{-1}h\,\mathrm{trG}_j)=\Xi(\dots)(h)$. The printed $\xi_j(\mathrm{trG}_{j+1}h\,\mathrm{trG}_j^{-1})$ differs whenever the frame changes are not trivial, and $\xi_j$ was not defined. The inverses in `scal0`/`scalG` and `kapG⁻¹` are Lean field inverses ($0^{-1}=0$); the printed $\mathrm{sc}_G$ was undefined where $\chi_{\rm fac}$ or a value of $\mu_T$ vanishes, although (Scal) and (Move) are asserted without (Pair). Joint (lines 46–48, 58–60): `e0Tw : D.e0Tw u μ φ (e0 c) (e y) = φ c y`; `pos : st.pos = hT.gat_pos u w hg`; `oneB : (st.loc β).B = (st.loc β').B`; `iw`, `pl` equal to `lev0At`.
Not re-derived inside D2: the 46 fields of `KerEntTied` (the printed text is a sketch; e.g. Lean fixes $\mathfrak c=$ `D.host.ccK`), the wording of (Pos) versus `LamPos`, the formation of $\Theta_j$ (`FrecG`, `thFOf`), the sub-clauses `TieStabAt`, `TieReadAt`, `TieSerAt` of (Ties$_j$). (Pair), (Move), (Away), (Scal), (K1), (Law), (LawIn), (Xi), (Del$_j$), (Dict) and (a) were checked against `PairOK`, `MoveTie`, `AwayTie`, `ScalGLt`, `ThetaSeriesDataHypothesesBelowMaximalLevel`, `KapLawLt`, `StabLawLt`, `XiEx`/`IsXi`, `Joint.At.Del`, `Joint.Dict`, `KerAtMu`, and match. Note: D2 (c) defines local data only at sites, while every Lean root of L5, L6, L14–L19 is stated for any label; the printed lemmas are these specialisations.

### res:P7.S5.R19.L13 — WRONG
Lean: `trueColumn_exists_chainCharts_kernelData_forms : … I.StdKer l Z t → Pdv.StdRd I l Z t → (pin iff …) → … → (∀ z, ∃ r, embLL r = chiD z) → ∀ u a, Nonempty (Port.JIn t u a)`; `jointsAtSplitUnramifiedPlaces_of_chainCharts : ∀ … (t : KerEntTied ex) μ, LatTied → (∀ u, Nonempty (JIn t u μ)) → JointsAt t μ`. `JIn` (JointCmpEmbeddingYAlt.lean:54-82) has fields Gd, Hh, rel, St, A, a, pins, tie, val, fin, ord, base, joint0, e0, jointCmpEmbeddingY, e0Tw, lev0, ch0, y0, fr0, rat, kin, chiD. The printed "chain-chart input" (only in this lemma) listed "column-reading" and "killed-fundamental-character" conditions that are not fields of `JIn` and omitted most fields, so the hypothesis of (b) did not determine what Lean assumes. Ledger: the proof of (a) must still name the χ_D-values, step rationality and seam algebraicity components.

### res:P7.S5.R19.L15, L16, L17 — DEVIATION
Lean roots: `AllSites (… S => J.Dict std → S.Scal)`, `… → S.Move`, `… → S.Away`. The printed versions added (Pos), (Pair). Both hold whenever (Dict) does ((Pos) by `site_place_induces_position_embeddings`, i.e. L6 (2); (Pair) by L15 (a)), so the printed forms were true but weaker. Proofs of L15 (b) and L17 use (Pos)/(Pair): Ledgers added. L16's proof uses only (Dict).

### res:P7.S5.R19.L22 — DEVIATION
Lean: `variable … (F : ∀ j, X.Lt j → X.Lt (j+1) → MvPowerSeries (T × Fin _ × Fin _) ℂ_[p])`, `pending_tuple_admissible D : adm7 D X (pendT X E hfin hst hLT pos F)`. Printed only the (AE2) family. Generalised; the proof does not use the shape of F.

### res:P7.S5.R19.L23 — DEVIATION
Lean first root: `constantCoeff Y.be = 0 → IsPlaceCofactorValuationLowerBound X Y.be j v g → Y.LowAt j v g`; `lowBound_of_series_bound_one_place` (hnu: `rowLen r = X.nuv v (j+1) (toFin s) (r+1)` for all r; hK: one-place `KvalGe` for all `U` with `IntS (inParam U)`) ⇒ `IsPlaceCofactorValuationLowerBound`. `nu` is 0 for index > `NN`, so the printed row clause (value for $\iota_2<\mathsf N_{i+1}$, 0 beyond) is equivalent. Statement kept; a sentence names the composite and the intermediate hypothesis. (The Lean line cannot be reordered by this audit.)

### res:P7.S5.R20.L1 — DEVIATION
`AlgTAll := ∀ D cc δ B χ, IsCurveIdeal → IsDisc… → IsChi → B.AlgT χ`; `Base.AlgT χ := ∀ N N' L L', admitted → ∀ t, (∃ a>0, a•t ∈ La) → ∀ α, taylor (U t (eNat χ N N' L L')) α ∈ Qbar`, with `taylor = iteratedFDeriv … 0 / factorials` (no differentiability). P6.S2.R08 (iii) also asserts "entire". Item (2) now states only the Taylor-coefficient algebraicity; L1's proof ("(2) is P6.S2.R08 (iii)") still covers it. For the editors: P6.S2.R08 (iii) (outside this batch) claims entireness, which this Lean input does not provide.

### res:P7.S6.R15.L10, L11, L12 — DEVIATION
`LowerMapTieS Tf := IsUnit (bZ u Tf.til.z0).det → ∀ ψ c P, P ∈ CSpan (lam m) → (∀ s, Tf.eWz ψ c s = fnOf … P …) → Tf.valP.eW (lowerMap ψ) c = fnOf … (brTen D u P)`; the antecedent holds by `bZ_isUnitS`. The notion was defined only in `res:P7.S6.R15.Ledger` (1)(c), after the three lemmas; now defined in L10. L12: Lean concludes `∃ P : Pend D u, ArchimedeanSignatureMatching P` (fields `br, coM, coP, coM_mem, coM_inj, coP_mem, coP_inj, Pt_eq, lat_co, pt_co (iff), gP, …`), more than (C1)–(C4); recorded in the statement.
