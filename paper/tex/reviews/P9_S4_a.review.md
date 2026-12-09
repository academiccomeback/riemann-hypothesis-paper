# Referee Review: `P9_S4_a.tex` (Part IX, Section 4, Units `P9.S4.R01`--`P9.S4.R06`)

Pre-repair tallies:
- **Blockers:** `2` (`P9.S4.R01`, `P9.S4.R06.L1`)
- **Majors:** `4` (`P9.S4.R03`, `P9.S4.R04`, `P9.S4.R06.L2`, `P9.S4.R06.L3`)
- **Minors:** `1` (`P9.S4.R06`)
- **Wrong statements:** `2` (`P9.S4.R01`, `P9.S4.R06.L1`; plus `3` deviating statements: `P9.S4.R03`, `P9.S4.R04`, `P9.S4.R06.L2`)
- **Build (`P9_S4_a_ref`):** `OK`, `pages=14`, `0` undefined control sequences, `0` multiply defined labels, `6` undefined external references (all to `\cref{res:A.9.7}` / `\cref{res:A.9.8}` outside this standalone section), `1` overfull `\hbox` (`38.77132pt` too wide at `P9_S4_a.tex:75`). Note `build_section.py` prints a spurious `! | ... | LaTeX Warning` line solely because the math factorial/delimiter or box warning wraps onto column 1 of `main.log:565` inside the overfull hbox report; zero TeX errors occurred.

---

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `P9.S4.R01` | `ReciprocityTheory.ChartRestriction.G.Out.AdmBase` | `WRONG` | (1) Functional equation on line 45 (`T_{c(\chi)}^*\phi_\alpha = \tau(\chi,\alpha)^{\mathsf{k}}\psi(\chi)^{\mathsf{k}}\phi_{\alpha+\chi}$) and bundle ($\mathcal{L}^{\otimes \mathsf{k}}$) contradict Lean `FamFE` / `famφ` / `famε`: in Lean (`ThickTransComp.lean:164-193`), $\phi_\alpha$ lives in $\mathcal{L}_\eta^{\otimes \mathsf{k}} \otimes (\mathrm{id}_{B_\eta}, c(\alpha)_\eta)^*\Lambda(\mathcal{L}_\eta)$ and satisfies $\phi_{\alpha+\mathsf{k}\chi} = \psi(\chi)^{\mathsf{k}}\tau(\chi,\alpha)\mathrm{rig}_\eta^{\mathsf{k}} \cdot T_{c(\chi)_\eta}^*\phi_\alpha$ (index shift $\alpha+\mathsf{k}\chi$, exponent $1$ on $\tau$, factor $\mathrm{rig}_\eta^{\mathsf{k}}$). (2) Line 7 omits $\pi^*(0_H^*\mathcal{L})$ from $\Lambda(\mathcal{L})$ and $\pi^*(0_H^*\mathcal{L})^{-1}$ from $\Theta(\mathcal{L})$ (Lean `cubeLB`, `abelian₂`, `Theta` in `CubeSymmetricSwapFirst.lean:150-161` include the $I=\emptyset$ term with exponent $(-1)^n$). (3) Line 54 claims an $\cO_E$-action commutes with `$c$, $\psi$, and $\mathrm{rig}_{\mathcal{L}}$`; Lean `DegPre.OAct` (`RosatiAdj.lean:62-66`) only requires $c(\alpha\chi)=\alpha\cdot c(\chi)$ (`c_lin`) and `tau_bal` (`TauBal`), NOT commutation with $\psi$ or $\mathrm{rig}$. (4) `IsPullDeg` on line 34 claims $(\mathrm{cub}',\mathrm{sym}')$ are pulled back, whereas Lean `IsPullDeg` (`UnifBaseChangeSt.lean:26-46`) only pulls back $(P,\mathrm{rig},X,c,\psi)$ (with $\psi$ extended over an open $W \subseteq S$). Also omits `GeometricallyConnected` on `IsAbelianScheme` (L15), relative dimension $\mathsf{g}$ and Zariski-local `Sym` on `PolAV` (L15), `PsiIn` trivialisation chart condition (L32), and definitions of $Q_{\mathsf{n}}(D,F)$ and the degeneration Weil pairing (L62). |
| `P9.S4.R03` | `GlobalTheory.T.exists_mumfordUniformisation_unitaryTypeTrait` | `DEVIATION` | `HypS` (`RigGen.lean:12-15`) uses unrigidified `LBIso`, whereas L75--76 strengthens this to `"as rigidified line bundles"`. Also `IsLocalHom \rho` is not explicitly written in the Lean theorem's conclusion (though automatic since $\rho$ is finite and injective between local domains). Overfull hbox (`38.77pt`) at L75. |
| `P9.S4.R04` | `GlobalTheory.Mum.exists_labCover_of_pelOK` | `DEVIATION` | In `(a)` Bullet 4 (L99), `LabCover` (`ExistsToricRankOne.lean:131`) also requires `LBIso U'.LG.L (P.L.L.pull β)` (the cubical line bundle on $G_{W'}$ agrees as a line bundle with the pullback of the cubical bundle on $G$), which is actively used in `(b)` (`HasSemiAbelianUniformisationOfLabelledCover.lean:71-75`). Minor: Bullet 4 should name the universal algebraically closed field $F$ extending $\mathrm{Frac}(W')$ with $\mathrm{Frac}(R')$-embedding $\overline{\mathrm{Frac}(R')} \hookrightarrow F$. |
| `P9.S4.R06.L1` | `GlobalTheory.T.exists_unitaryPELType_factor_degData` | `WRONG` | L150 writes $\mathcal{L} \cong (\mathrm{inc}, \eta_O(f_{\mathrm{tr}}) \circ \mathrm{inc})^*\Lambda(\mathcal{L}')$, which equates a bundle on $B$ with a bundle on $B \times_S B$. Lean `Factor.w` (`TateProductRigidificationTrivial.lean:43`) has $\Lambda(\mathcal{L}) \cong (\mathrm{inc}, \eta_O(f_{\mathrm{tr}}) \circ \mathrm{inc})^*\Lambda(\mathcal{L}')$ (`abelian₂ D.P.A D.P.L`). Minor: specify in (iii) that $O$ is a (not necessarily commutative) ring with involution. |
| `P9.S4.R06.L2` | `GlobalTheory.T.exists_ringAction_extension_to_uniformised_semiAbelian` | `DEVIATION` | L176 claims $(\eta_G(s),\mathrm{id}_G)^*\Lambda(\mathcal{L}_G) \cong (\mathrm{id}_G,\eta_G(s^*))^*\Lambda(\mathcal{L}_G)$ at every finite thickening $G_{\mathsf{e}}$. Lean `UnifPre.OLinear` (`DegOUnif.lean:26-37`) makes no such assertion at $G_{\mathsf{e}}$; instead it asserts $\mathrm{gen} \circ \eta_G(s)_\eta = \eta_A(s)\circ\mathrm{gen}$, $\pi_{\mathsf{e}}\circ\eta_G(s)|_{G_{\mathsf{e}}} = \eta_O(s)|_{B_{\mathsf{e}}}\circ\pi_{\mathsf{e}}$, and that $\eta_G(s)|_{G_{\mathsf{e}}}$ acts on $T_{\mathsf{e}} = \underline{\Hom}(X,\mathbb{G}_m)$ via $\chi \mapsto s^*\cdot\chi$, alongside Rosati compatibility of $\eta_A$ on $(A_\eta,\mathcal{L}_A)$. Also Lean quantifies `∃` (`exists_oLinear_of_oAct`), though uniqueness follows from `uniformisedGroup_endomorphism_unique_of_thickening_action` + `eq_of_generic`. |
| `P9.S4.R06.L3` | `GlobalTheory.Mum.IdemImage.isSemiAbelian_image` | `EXACT` | Both roots (`isSemiAbelian_image`, `idempotentFactor_uniformised_of_degData_factor`) match; minor clarification in (ii) that $\Lambda(\mathcal{L}_{G_1})$ agrees as a line bundle with the pullback to $G_1 \times_{\operatorname{Spec} R_1} G_1$ of $(\iota_G,\eta_{G'}(f_{\mathrm{tr}})\circ\iota_G)^*\Lambda(\mathcal{L}_{G'})$. |
| `P9.S4.R06` | `GlobalTheory.T.hasSemiAbelianUniformisation_complete_normal_base` | `EXACT` | Matches `HasSemiAbelianUniformisationCompleteNormalBaseStatement.lean` and `GlobalTheory.Mum.Has` (`ExistsToricRankOne.lean:34-36`). |

---

## Per-Unit Referee Findings

### 1. `P9.S4.R01` (`definition`, `\Origin{F}`) — **Verdict: BLOCKER**

**Lean evidence (`STATEMENT-READ` / `PROOF-READ`):**
- `ReciprocityTheory.ChartRestriction.G.Out.AdmBase`, `DegPre`, `DegData`, `DegPre.famφ`, `DegPre.famε`, `DegPre.FamFE`, `DegPre.famMult`, `DegPre.PsiEven`, `DegPre.TauBimult`, `DegPre.PsiIn` (`ExtensionDescent/ThickTransComp.lean:20-193`)
- `ReciprocityTheory.ChartRestriction.G.Out.Sym`, `Rigidified`, `RelAmple`, `KTriv`, `PolAV` (`ExtensionDescent/NonzeroLocus.lean:19-74`)
- `ReciprocityTheory.ChartRestriction.G.Semi.IsAbelianScheme`, `IsSemiAbelian` (`SemiabelianSchemes/AbelianSchemeQuotients/IsAbelianScheme.lean:13-49`)
- `ReciprocityTheory.ChartRestriction.G.Semi.cubeLB`, `abelian₂`, `Theta`, `CubicalStr` (`SemiabelianSchemes/CubicalStructures/CubeSymmetricSwapFirst.lean:150-187`)
- `ReciprocityTheory.ChartRestriction.G.Out.GtCoord`, `UnifPre` (`ExtensionDescent/DegUnif.lean:51-179`)
- `ReciprocityTheory.ChartRestriction.G.Out.Unif`, `UnifPre.Expands`, `UnifPre.ExpandsAt`, `UnifPre.ExpBij` (`ExtensionDescent/DegExp.lean:92-145`)
- `ReciprocityTheory.ChartRestriction.G.Out.IsPullDeg` (`ExtensionDescent/UnifBaseChangeSt.lean:26-46`)
- `ReciprocityTheory.ChartRestriction.G.Out.DegPre.OAct`, `DegPre.TauBal`, `PolAV.OAct`, `RosatiAdj` (`ExtensionDescent/RosatiAdj.lean:29-66`)
- `ReciprocityTheory.ChartRestriction.G.Out.GtPtF`, `QkPt`, `QkPt.Equiv`, `PhiRel`, `WeilQkIs` (`ExtensionDescent/GtPtBridgeSt.lean:39-126`)
- `ReciprocityTheory.ChartRestriction.G.Geo.Tor.Host`, `Datum` (`BirationalGeometry/ToroidalCompactification/TwoWeightEqOneAddRoot.lean:14-50`)
- `ReciprocityTheory.ChartRestriction.G.Geo.Tor.TraceFormTwistIso`, `TateIsoQ`, `QkAdd`, `QkAct` (`BirationalGeometry/ToroidalCompactification/UniformisationConclusion.lean:43-143`)
- `GlobalTheory.Mum.Base`, `PelOK` (`Definitions/Divisors/ExistsToricRankOne.lean:25,90-98`), `GlobalTheory.LN.CDvr` (`Degenerations/AdmissiblePadicIntMaximalIdeal.lean:1-40`)

**Errors and fixes:**
1. **[WRONG] $\Lambda(\mathcal{L})$ and $\Theta(\mathcal{L})$ omit empty-subset factor (`tex:7`):** `cubeLB` defines the alternating tensor product over $I \subseteq \{1,\dots,n\}$ with exponent $(-1)^{n - |I|}$, including $I = \emptyset$. Thus $\Lambda(\mathcal{L}) := \mu_H^*\mathcal{L} \otimes \mathrm{pr}_1^*\mathcal{L}^{-1} \otimes \mathrm{pr}_2^*\mathcal{L}^{-1} \otimes \pi_{H^2}^*(0_H^*\mathcal{L})$ and $\Theta(\mathcal{L})$ includes $\pi_{H^3}^*(0_H^*\mathcal{L})^{-1}$, where $\pi_{H^n} \colon H^n \to S$ is the structure morphism. Without this factor, $\tau(\chi_1,\chi_2) := \psi(\chi_1+\chi_2)\psi(\chi_1)^{-1}\psi(\chi_2)^{-1}\mathrm{rig}_\eta^{-1}$ (`tex:26`) fails to trivialise $(c(\chi_1)_\eta,c(\chi_2)_\eta)^*\Lambda(\mathcal{L})^{-1}$, and $(0_B^*\mathcal{L})^{\otimes 2}$ in `TraceFormTwistIso` (`tex:58`) does not balance.
2. **[WRONG] Functional equation and bundle in Mumford uniformisation (`tex:43-47`):** Lean `DegPre.famφ`, `famε`, `FamFE`, `famMult` (`ThickTransComp.lean:164-187`) show $\phi_\alpha$ is a global section on $B_\eta$ of $\mathcal{L}_\eta^{\otimes(\mathsf{k}-1)} \otimes T_{c(\alpha)_\eta}^*\mathcal{L}_\eta \otimes c(\alpha)_\eta^*\mathcal{L}_\eta^{-1} \otimes \pi_{B_\eta}^*(0_{B_\eta}^*\mathcal{L}_\eta) = \mathcal{L}_\eta^{\otimes \mathsf{k}} \otimes (\mathrm{id}_{B_\eta},c(\alpha)_\eta)^*\Lambda(\mathcal{L}_\eta)$, and `FamFE` is
   \[
     \phi_{\alpha + \mathsf{k}\chi} = \psi(\chi)^{\mathsf{k}} \tau(\chi,\alpha) \mathrm{rig}_\eta^{\mathsf{k}} \cdot T_{c(\chi)_\eta}^* \phi_\alpha
   \]
   via the canonical theorem-of-the-cube isomorphism (exponent $1$ on $\tau$, index shift $\alpha + \mathsf{k}\chi$, and $\mathrm{rig}_\eta^{\mathsf{k}}$), while `Expands` clears a denominator $\lambda_0 \in R \setminus \{0\}$ so $\lambda_0 s$ extends to $G$, $\lambda_0 \phi_\alpha$ extends to $B$, and $w_{\mathsf{e}}^{\otimes \mathsf{k}} \cdot \sigma|_{G_{\mathsf{e}}} = \sum_\alpha \pi_{\mathsf{e}}^*(\varphi_\alpha|_{B_{\mathsf{e}}}) \vartheta_{\mathsf{e}}(\alpha)^{-1}$ modulo $I^{\mathsf{e}+1}$ (only finitely many nonzero terms modulo $I^{\mathsf{e}+1}$). Replace L43--47 with this exact formulation.
3. **[WRONG] $\cO_E$-action on pre-degeneration datum (`tex:54`):** Replace `"commuting with $c$, $\psi$, and $\mathrm{rig}_{\mathcal{L}}$"` with the actual Lean fields of `DegPre.OAct`: $c(\alpha\chi) = \alpha\cdot c(\chi)$ (`c_lin`) and the balanced-period condition `TauBal` (for every $\alpha \in \cO_E$ and any trivialisation $u$ of $(\alpha,\mathrm{id}_B)^*\Lambda(\mathcal{L}) \otimes (\mathrm{id}_B,\bar\alpha)^*\Lambda(\mathcal{L})^{-1}$ on $B \times_S B$ trivial at $(0_B,0_B)$, $(c(\chi_1)_\eta,c(\chi_2)_\eta)^*u \cdot \tau(\alpha\chi_1,\chi_2) = \tau(\chi_1,\bar\alpha\chi_2)$ for all $\chi_1,\chi_2 \in X$). Also specify Zariski-local symmetry / Rosati compatibility on $S$ (`Sym`, `RosatiAdj`).
4. **[DEVIATION] `IsPullDeg` (`tex:34`):** Drop $(\mathrm{cub}',\mathrm{sym}')$ from the pullback definition (`IsPullDeg` only matches $(P,\mathrm{rig},X,c,\psi)$, with $\psi$ extending across an open $W \subseteq S$ whose preimage contains $S'_\eta$).
5. **[MINOR] Unfolding / precision gaps:**
   - L15: add `geometrically connected fibres` to `IsAbelianScheme`; include relative dimension $\mathsf{g} \in \N$ and clarify `Sym` is Zariski-local (unrigidified) on $B$, whereas global symmetry `sym` compatible with $\mathrm{rig}_{\mathcal{L}}$ lives on $D$.
   - L32: clarify `PsiIn` means for every affine open chart $V \subseteq S$ over which $c(\chi)$ lands in a trivialising open of $\mathcal{L}$, the resulting element of $\mathrm{Frac}(R)$ (more precisely, $\mathcal{O}_S(V)$ over $S_\eta \cap V$) comes from $I\cdot\mathcal{O}_S(V)$, and for each $\mathsf{n} \in \N$ this fails with $I^{\mathsf{n}}$ for only finitely many $\chi$.
   - L62: define $Q_{\mathsf{n}}(D,F)$ (quotient of pairs $(y,g) \in X \times B^\natural(F)$ with $[\mathsf{n}]g = \iota(y)$ modulo $(y,g) \sim (y+\mathsf{n}z, g+\iota(z))$, explaining $B^\natural(F)$ via trivialisations $s(\chi)$ of $(c(\chi)_F,b)^*\Lambda(\mathcal{L})_F$ and $\iota(y) = (c(y)_F, \tau(y,\cdot))$ as in `GtPtF`/`QkPt`) and the degeneration Weil pairing `WeilQkIs` (commutator scalar $\zeta \in F^\times$ of theta-operator lifts $\Phi(p,w)$ acting on formal $\mathsf{n}$-theta families, plus compatibility under $(y,g) \mapsto (y,[\mathsf{m}]g)$ for the tower).

---

### 2. `P9.S4.R03` (`theorem`, `\Origin{R}`) and `P9.S4.R03.rem` (`remark`) — **Verdict: MAJOR**

**Lean evidence (`PROOF-READ` / `STATEMENT-READ`):**
- `GlobalTheory.T.exists_mumfordUniformisation_unitaryTypeTrait` (`ExistsMumfordUniformisationUnitaryTypeTraitStatement.lean:12-14`)
- `GlobalTheory.MumTrait.exists_unif_of_pelOK` (`ExistsMumfordUniformisationUnitaryTypeTrait.lean:18-31`)
- `GlobalTheory.ZH.HypS` (`Definitions/Degenerations/RigGen.lean:12-15`)
- `GlobalTheory.UTraitHyp.hypS_generic` (`LineBundleSymmetryHypothesisGenericUnitaryUnifor.lean:18-26`, proving `GlobalTheory.T.lineBundleSymmetryHypothesis_generic_unitary_uniformised`)
- `GlobalTheory.TraitArc.exists_input_recovering` (`ExistsArcDatumRecoveringUnitaryDataCompleteDVR.lean:1-120`), `Model.N3`, `Model.N4`, `ArcIn` (`UniformisationConclusion.lean:119-221`)
- `GlobalTheory.Published.MumfordConstruction` (`PublishedTheorems/AutomorphicForms₂/MumfordConstruction.lean:11-22`)

**Issues and fixes:**
1. **[DEVIATION — Statement, L75--76]:** `HypS` uses `LBIso` (unrigidified line-bundle isomorphism), not rigidified line-bundle isomorphism. Change `"as rigidified line bundles"` to `"as line bundles"`. Also note in prose/evidence that `IsLocalHom \rho` follows automatically from $\rho$ being finite and injective between local domains.
2. **[MAJOR — Proof, L83]:** The proof (`\Origin{R}`) writes `(formalized on the generic fibre as \LeanRef{GlobalTheory.T.lineBundleSymmetryHypothesis_generic_unitary_uniformised})` for the descent of `TraceFormTwistIso` (`tw_0`) through Fourier--Jacobi uniformisation. Reading `hypS_generic` (`LineBundleSymmetryHypothesisGenericUnitaryUnifor.lean:18-26`) proves this pointer is **false**: `hypS_generic` only pulls back the pre-existing `t.prim` isomorphism of a moduli `SAB` object $t$ to $A_\eta$, and does NOT deduce `HypS` from `TraceFormTwistIso` via Fourier--Jacobi! Fix: remove `lineBundleSymmetryHypothesis_generic_unitary_uniformised` from the `\Origin{R}` proof of `R03`, explain directly from Mumford's construction / Faltings--Chai Ch.~III §§4--6 that `tw_0` + `TraceFormTwistIso` shows $(\mathcal{L}, c, \psi)$ and $((\mathrm{id}_B,w_0)^*\Lambda(\mathcal{L}), \dots)$ agree as degeneration data (hence induce isomorphic line bundles on $G$ and $A_\eta$), and mention `lineBundleSymmetryHypothesis_generic_unitary_uniformised` accurately inside `R03.rem` where the formalisation's `SAB` moduli route is summarised.
3. **[MAJOR — Remark `R03.rem`, L87]:** Claims `PartI` has `"boundary uniformisation clauses over complete regular local bases"`. In Lean (`UniformisationConclusion.lean:122-128`), `Model.N3` quantifies over arbitrary **complete Noetherian normal local bases of characteristic~$0$**, and `Model.N4` uses integral arc data `ArcIn`. Replace `"complete regular local bases"` with `"complete normal local bases (and arc-data boundary liftings)"` matching `N3`/`N4`. Also rename reserved symbol `X_o` to `X_l` (Rule C.1: `o` is reserved).
4. **[MINOR — Build, L75]:** Display equation causes an overfull `\hbox` (`38.77132pt`). Split into two lines (e.g., `multline*` or aligned lines).

---

### 3. `P9.S4.R04` (`theorem`, `\Origin{F}`) — **Verdict: MAJOR**

**Lean evidence (`PROOF-READ` / `STATEMENT-READ`):**
- `GlobalTheory.Mum.exists_labCover_of_pelOK`, `exists_odd_prime_isUnit_in_localRing` (`ExistsLabelledCoverUnitaryPELTypeFiniteExt.lean:26-63`)
- `GlobalTheory.Mum.LabCover` (`ExistsToricRankOne.lean:102-140`)
- `GlobalTheory.Mum.Enlarge.exists_rational_ext`, `GlobalTheory.Mum.exists_finExt_galEqN` (`ExistsFiniteExtRationalTorsionUniformisedTrait.lean:24-57`, `ExistsFiniteExtensionGaloisEquivariantLabels.lean:21-40`)
- `GlobalTheory.Mum.exists_uCover`, `GlobalTheory.Mum.UCover.labCover` (`ExistsUniformisedCoverFiniteExtOfSymmetric.lean:20-40`, `NonemptyLabelledCoverOfOddPrime.lean:38-94`), `recognition_degData_labels_at_every_trait` (`RecognitionDegDataLabelsAtEveryTraitStatement.lean:12-14`)
- `GlobalTheory.Mum.hasFin_of_labCover` (`HasSemiAbelianUniformisationOfLabelledCover.lean:43-78`)
- `GlobalTheory.Mum.SecsAsm.secs_exists`, `GlobalTheory.Mum.Ext`, `IntFam`, `GlobalTheory.Mum.SecEmb.emb_of_secs`, `GlobalTheory.Mum.exists_near`, `GlobalTheory.Mum.descend_of_near`, `GlobalTheory.Mum.Ident.exists_finExt_unif` (`ExistsSectionsPrescribedReductionFiniteExt.lean`, `ExistsLeadOfUnif.lean:20-61`, `ExistsClosedFibreThetaEmbeddingOfSections.lean:85-107`, `ExistsSmoothModelNearClosedFibreEmbedding.lean:19-89`, `SemiAbelianDescendsOfDescendsNearClosedFibre.lean:14-26`, `ExistsFiniteExtensionUniformisationOfTraitUnif.lean:69-101`)
- `GlobalTheory.Mum.has_of_hasFin`, `GlobalTheory.GalClosure.exists_galois_finExt_isLocalHom`, `GlobalTheory.Mum.has_of_galois_action`, `GlobalTheory.Mum.exists_near_galois_quotient`, `GlobalTheory.Mum.has_of_galAct` (`HasSemiAbelianUniformisationOfFiniteExt.lean:1-31`, `ExistsGaloisClosureLocalDomainExtension.lean:89-113`, `UniformisedSemiAbelianGaloisDescent.lean:18-29`, `ExistsNearGaloisQuotient.lean:19-26`, `HasOfGalAct.lean:19-30`)

**Issues and fixes:**
1. **[DEVIATION — Statement `(a)`, L99]:** `LabCover.trait` (`ExistsToricRankOne.lean:131`) also requires `LBIso U'.LG.L (P.L.L.pull β)` (the cubical line bundle of the trait uniformisation agrees as a line bundle with the pullback of $P.\mathcal{L}$ on $G$). Add this clause to the trait-uniformisation bullet (it is used in `(b)` at `HasSemiAbelianUniformisationOfLabelledCover.lean:71-75`). Clarify field embedding $F/\mathrm{Frac}(W')$ extending $\overline{\mathrm{Frac}(R')} \hookrightarrow F$ in Bullet 4.
2. **[MAJOR — Proof `(a)`, L115]:** Claims `"generated by the values of the \mathsf{p}^2-torsion (or level-N theta values)"`. In Lean (`ExistsFiniteExtRationalTorsionUniformisedTrait.lean:28-56` + `ExistsFiniteExtensionGaloisEquivariantLabels.lean:33-39`), the finite extension trivialises $\Gal$-action on **$\mathsf{p}$-torsion** ($Q_{\mathsf{p}}$ and $A[\mathsf{p}]$), and Galois equivariance at all powers $\mathsf{p}^{\mathsf{j}}$ then follows from **Serre's lemma** (`thetaLevelLabels_galoisConj_eq_serreLemma` + `torsionLabels_galois_all_levels_of_squares`) applied to theta series at square levels $(\mathsf{p}^{\mathsf{i}})^2$. Also drop the unnecessary invocation of excellence/Nagata for integral closure finiteness over a complete Noetherian domain in characteristic $0$.
3. **[MAJOR — Proof `(a)`, L117]:** Falsely claims that for an arbitrary DVR trait $\xi \colon \operatorname{Spec} W \to S$, one applies `\cref{res:P9.S4.R03}` over $W'$ and uses uniqueness of semi-abelian extension over DVRs. In Lean (`NonemptyLabelledCoverOfOddPrime.lean:55-87`, calling `recognition_degData_labels_at_every_trait`), `UCover` (pulled back from Zarhin's projective model `zhSt_holds`, `\cref{res:A.9.7}`) **already** supplies a trait uniformisation of $G_{W'}$ by *some* degeneration datum $D'_W$ over $W'$, and the proof **recognises** that $D'_W$ is a pullback of $D'$ matching `lab` at all $\mathsf{p}^{\mathsf{j}}$ using `OneTrait`, $\Gal$-equivariance at $\mathsf{p}^{\mathsf{j}}$, and ultrametric comparison of period ratios $\tau$. Moreover, `nonempty_labelled_cover_of_odd_prime` (`dom=127`) is a real recognition argument and must be sketched as such rather than delegated via `\LeanRef`.
4. **[MAJOR — Proof `(b)`, L123--129]:**
   - Step 1 cites huge non-routine theorems (`exists_sections_prescribed_reduction_finite_ext` `dom=488`, `exists_labelledCover_embedding_closedFibre` `dom=691`) as `\LeanRef`s while giving a vague/inaccurate summary: it falsely claims `S_1 = (S \times_{\operatorname{Spec} R} \operatorname{Spec} R_1)_{\mathrm{red}}^\nu` and $\mathsf{k} = \mathsf{p}^{\mathsf{j}} \ge 3$ (Lean takes $R_1 = R$ in `exists_secs_finExt`, uses the Raynaud torus extension $Y_{\mathrm{Ray}} \to \operatorname{Spec} R$ (`Ext D`), constructs integral theta families `IntFam` with prescribed leading terms at closed-fibre monomials for sufficiently large $\mathsf{k} = \mathsf{p}^{\mathsf{j}}$ together with a $1$-theta nonvanishing section $\theta$, descends them via `lab` and trait uniformisations, and extends across a finite integral birational modification $S_1 \to S$ via `extend_finiteModif` / `emb_of_secs`!).
   - Step 2 falsely states the smooth neighbourhood $N.U$ `"contains the generic fibre of A_1"` (it is a smooth separated quasi-compact scheme over $\operatorname{Spec} R_1$ whose base change to $S_1$ is an open neighbourhood of the closed fibre of $G_1$), and treats large real descent theorems (`exists_smooth_model_near_closedFibre_embedding` `dom=257`, `semiAbelian_descends_of_closedFibre_embedding` `dom=388`, `descend_of_near` `dom=207`) as `\LeanRef` pointers. Sketch the Stein-factorisation descent of the locally closed chart over $\operatorname{Spec} R_1$, the group-chunk descent near the closed fibre, and Weil/Raynaud extension cleanly, keeping `\LeanRef`s only for genuine routine pieces.
   - Step 3 should trace `exists_finExt_unif`: splitting `EvenOn` over a finite extension $R_1 \to R'$, uniformising $\bar G_{R'}$ by *some* $D_2$, finding a common dominating domain/DVR pullback (`exists_common_pullDeg_trait_and_base_uniformisation`), and descending to a finite extension of $R_1$ (`unif_along_finExt`).
5. **[MAJOR — Proof `(c)`, L134]:** Cites `uniformised_semiAbelian_galois_descent` (`dom=380`) as a `\LeanRef` and skips the Lean mechanism: forming the $\Gamma$-invariant open neighbourhood $H \subseteq G''$ around the closed fibre, descending $H/\Gamma$ to a smooth neighbourhood $N$ over $\operatorname{Spec} R$ (`exists_near_galois_quotient`), extending via `descend_of_near`, descending $A''$ and the cubical bundle $P''$ (checking `EvenOn`), uniformising via `exists_uniformisation_completeLocal_evenOnTorus`, and identifying the resulting datum with $D$ via `has_of_galAct` / `nonempty_degData_iso_of_galoisDescendedGroup`.

---

### 4. `P9.S4.R06.L1` (`lemma`, `\Origin{F}`) — **Verdict: BLOCKER**

**Lean evidence (`PROOF-READ`):**
- `GlobalTheory.T.exists_unitaryPELType_factor_degData` (`ExistsUnitaryPELTypeFactorDegDataStatement.lean`)
- `GlobalTheory.Mum.exists_pelOK_factor` (`ExistsUnitaryPELTypeFactorDegData.lean:20-28`)
- `GlobalTheory.Mum.Factor`, `Factor.Alg` (`TateProductRigidificationTrivial.lean:21-60`, `FacAlg.lean:10-13`)
- `GlobalTheory.Mum.TensO`, `symUnitOf`, `TensO.idem`, `TensO.binv`, `TensO.idem_binv_alg`, `Tens.nonempty_factor` (`InvTranspose.lean:15-175`, `ExistsAlgebraicFactorOfUnimodularTensor.lean:24-110`)
- `GlobalTheory.Mum.tens_pelOK` (`TensorDegDataUnitaryType.lean:16-31`)

**Errors and fixes:**
1. **[WRONG — Statement, L150]:** Writes $\mathcal{L} \cong (\mathrm{inc}, \eta_O(f_{\mathrm{tr}}) \circ \mathrm{inc})^*\Lambda(\mathcal{L}')$, conflating $\mathcal{L}$ on $B$ with a bundle on $B \times_S B$. Change LHS to **$\Lambda(\mathcal{L})$** matching Lean `Factor.w`.
2. **[BLOCKER — Proof, L172]:** Sets **$f_{\mathrm{tr}} = 1 \in O$** and claims **$e_{\mathrm{id}}$ is symmetric**, both of which are mathematically **FALSE**:
   - Let $S := W + W^T \in \GL_{\mathsf{N}}(\Z)$ (symmetric positive-definite unimodular, with $W = S\rho(w_0)$, whereas $W$ itself is not symmetric).
   - The involution on $O = M_{\mathsf{N}}(\Z)$ is $A^* := S^{-1} A^T S$ (`InvTranspose.lean:43-44`). For $e_{\mathrm{id}} = E_{00}$, $e_{\mathrm{id}}^* = S^{-1}E_{00}S \ne E_{00}$ in general, so $e_{\mathrm{id}}$ is **not** symmetric!
   - Setting $f_{\mathrm{tr}} = 1$ fails both $g_{\mathrm{inv}}(e_{\mathrm{id}}^* f_{\mathrm{tr}} e_{\mathrm{id}}) = e_{\mathrm{id}}$ (when $S_{00} > 1$) and the $\Lambda(\mathcal{L})$ pullback identity! In Lean (`TensO.binv`, `TensO.idem_binv_alg`), **$f_{\mathrm{tr}} := S^{-1}$** and **$g_{\mathrm{inv}} := S$** with $\mathsf{b} := S_{00} \ge 1$. Direct matrix verification: $f_{\mathrm{tr}}^* = S^{-1}(S^{-1})^T S = S^{-1} = f_{\mathrm{tr}}$, $e_{\mathrm{id}}^* f_{\mathrm{tr}} e_{\mathrm{id}} = S^{-1} E_{00}$, $e_{\mathrm{id}}^* e_{\mathrm{id}} = S^{-1} E_{00} S E_{00} = S_{00} S^{-1} E_{00} = \mathsf{b}(e_{\mathrm{id}}^* f_{\mathrm{tr}} e_{\mathrm{id}})$, and $g_{\mathrm{inv}}(e_{\mathrm{id}}^* f_{\mathrm{tr}} e_{\mathrm{id}}) = E_{00} = e_{\mathrm{id}}$.
3. **[MAJOR — Proof, L168--170]:** Clarify $W$ vs symmetric $S = W + W^T$ in L168 (L168 calls $W$ symmetric, whereas in Lean $W + W^T$ is symmetric unimodular positive-definite and $W = (W+W^T)\rho(w_0)$); also sketch the real steps inside `tens_pelOK` (`dom=249`: divisibility of $\mathsf{N} = [\cO_E:\Z]s$, constructing $\Lambda$ with signature $s^+=s^- = s(\mathsf{g}+\rk_\Z X)$, matching $\Lie$ multiplicities via $\rk_{\cO_E}(X')$, and building symplectic evaluation bases for $Q_{\mathsf{n}}(D',F)$) rather than hiding a `dom=249` theorem behind a routine `\LeanRef`.

---

### 5. `P9.S4.R06.L2` (`lemma`, `\Origin{F}`) — **Verdict: MAJOR**

**Lean evidence (`PROOF-READ`):**
- `GlobalTheory.T.exists_ringAction_extension_to_uniformised_semiAbelian`, `GlobalTheory.Mum.exists_oLinear_of_oAct` (`ExistsRingActionExtensionToUniformisedSemiAbelia.lean:18-66`)
- `GlobalTheory.T.mumford_formalEndomorphism_algebraic`, `GlobalTheory.Mum.formalEnd_algebraic` (`MumfordFormalEndomorphismAlgebraic.lean:18-26`, `dom=379`)
- `GlobalTheory.T.mumford_thickening_endomorphism_maps_sections`, `exists_genericFibreHom_of_formalSectionRatios`, `semiAbelian_genericFibre_hom_extends_normal_noetherian`, `thickening_eq_of_generic_section_ratios` (statements and `GenericEnd.main` in `ExistsGenericEndomorphismMumfordRingAction.lean:14-25`)
- `GlobalTheory.Mum.GenericEnd.exists_generic_of_formal` (`ExistsGenericOfFormal.lean:34-46`), `UnifPre.OLinear` (`DegOUnif.lean:26-37`)

**Issues and fixes:**
1. **[DEVIATION — Statement, L176]:** Drop the unformalised claim `"and the cubical bundle satisfies (\eta_G(s),\mathrm{id}_G)^*\Lambda(\mathcal{L}_G) \cong (\mathrm{id}_G,\eta_G(s^*))^*\Lambda(\mathcal{L}_G) at every finite thickening G_{\mathsf{e}}"`. State the exact `OLinear` conditions: $\mathrm{gen}\circ\eta_G(s)_\eta = \eta_A(s)\circ\mathrm{gen}$, $\pi_{\mathsf{e}}\circ\eta_G(s)|_{G_{\mathsf{e}}} = \eta_O(s)|_{B_{\mathsf{e}}}\circ\pi_{\mathsf{e}}$, and $\eta_G(s)|_{G_{\mathsf{e}}}$ acts on $T_{\mathsf{e}} = \underline{\Hom}(X,\mathbb{G}_m)$ via $\chi \mapsto s^*\cdot\chi$, with $\eta_A$ Rosati-compatible on $(A_\eta,\mathcal{L}_A)$ (and $\eta_A,\eta_G$ uniquely determined by these thickening reductions).
2. **[MAJOR — Proof, L181--185]:** Reverses what `mumford_formalEndomorphism_algebraic` (`dom=380`) and `exists_generic_of_formal` (`dom=2`) do, and misdescribes `mumford_formalEndomorphism_algebraic` as a routine verification! In Lean:
   - First `mumford_formalEndomorphism_algebraic` directly algebraises $(h_{\mathsf{e}})$ to $g \colon G \to G$ in four steps: (1) $(h_{\mathsf{e}})$ induces an action $S_{\mathsf{k}} \colon H^0(G, \mathcal{L}_G^{\otimes \mathsf{k}}) \to H^0(G, \mathcal{L}_G^{\otimes N\mathsf{k}})$ preserving section ratios modulo every $I^{\mathsf{e}+1}$ and nonvanishing at some $\mathsf{k} \ge 3$ (`mumford_thickening_endomorphism_maps_sections`); (2) passing to homogeneous section ratios on projective charts produces a generic-fibre homomorphism $\varphi \colon G_\eta \to G_\eta$ (`exists_genericFibreHom_of_formalSectionRatios`); (3) `\cref{res:A.9.7}` extends $\varphi$ over normal Noetherian $R$ to $g \colon G \to G$ (`semiAbelian_genericFibre_hom_extends_normal_noetherian`); and (4) comparing generic section ratios recovers $g|_{G_{\mathsf{e}}} = h_{\mathsf{e}}$ (`thickening_eq_of_generic_section_ratios`).
   - Then `exists_generic_of_formal` trivially conjugates $g_\eta$ by `gen` to define $\eta_A(s) := \mathrm{gen} \circ g_\eta \circ \mathrm{gen}^{-1}$.
   - Finally `uniformisedGroup_endomorphism_unique_of_thickening_action` (`dom=2`) gives ring axioms and `rosatiAdjoint_genericFibre_of_acts_star` (`dom=1`) transfers Rosati adjointness to $A_\eta$.
   Rewrite L181--185 accordingly, sketch `mumford_formalEndomorphism_algebraic` cleanly as a real argument (using `\LeanRef` only on the routine extension/conjugation/uniqueness/Rosati steps), and rename $b_{\mathsf{e}}$ to $h_{\mathsf{e}}$ (avoiding reserved `b`, Rule C.1).

---

### 6. `P9.S4.R06.L3` (`lemma`, `\Origin{F}`) — **Verdict: MAJOR**

**Lean evidence (`PROOF-READ`):**
- `GlobalTheory.Mum.IdemImage.isSemiAbelian_image` (`IsSemiAbelianImage.lean:15-24`)
- `GlobalTheory.Mum.factor_unif` (`IdempotentFactorUniformisedOfDegDataFactor.lean:20-41`)
- `GlobalTheory.Mum.FactorTrait.factor_unif_at_trait` (`SemiabelianUniformizationLinearActionTransfer.lean:43-56`, `dom=456`)
- `GlobalTheory.Mum.pairing_factor_mumford`, `pairing_kernel_trivial`, `FactorSym.main`, `factorPairing_add` (`FactorPairingMumfordBundlePrincipalPolarisation.lean:21-30`, `PairingKernelTrivial.lean:16-47`, `FactorPairingAdd.lean:139-144`)
- `GlobalTheory.Mum.exists_finExt_evenCP_of_factor_extLam`, `GlobalTheory.Mum.exists_even_package_of_ext`, `GlobalTheory.Mum.FactorIdent.samePol_pull`, `GlobalTheory.Mum.samePol_unif_finExt` (`ExistsEvenCubicalStructureOfIdempotentFactorBiex.lean:21-50`, `ExistsEvenCubicalStructureOfGenericPolarisationE.lean:112-154`, `UniformisationPulledBackFactorSamePolarisation.lean:21-62`, `SamePolarisedDataUniformiseFiniteExtension.lean:21-54`)

**Issues and fixes:**
1. **[MINOR — Statement, L192]:** Clarify $\Lambda(\mathcal{L}_{G_1})$ is isomorphic as a line bundle to the pullback to $G_1 \times_{\operatorname{Spec} R_1} G_1$ of $(\iota_G, \eta_{G'}(f_{\mathrm{tr}})\circ \iota_G)^*\Lambda(\mathcal{L}_{G'})$.
2. **[MAJOR — Proof `(ii)`, L200]:** Invents a non-existent bundle construction `"\mathcal{L}_G := (\mathrm{id}_G, g_{\mathrm{inv}}\text{-part})"` and `"extract the required \mathsf{b}-th / 2-nd root"`, and delegates `semiabelian_uniformization_linear_action_transfer` (`dom=457`) as if routine. Replace L200 with the actual Lean proof:
   - $G_\eta$ is an abelian scheme as a retract of $G'_\eta \cong A'_\eta$. Form the biextension bundle $Q := (\iota_G, \eta_{G'}(f_{\mathrm{tr}}) \circ \iota_G)^*\Lambda(\mathcal{L}_{G'})$ on $G \times_{\operatorname{Spec} R} G$.
   - Using the three algebraicity identities for $(e_{\mathrm{id}}, f_{\mathrm{tr}})$, $Q_\eta$ is symmetric (`e_id^* f_tr e_id = e_id^* f_tr^* e_id`), additive (`cubG` on $\mathcal{L}_{G'}$), diagonally relatively ample (`e_id^* e_id = \mathsf{b}\,(e_id^* f_tr e_id)`), and has trivial Mumford kernel (`g_inv(e_id^* f_tr e_id) = e_id` forces any kernel point $x$ to satisfy $x \cdot e_{\mathrm{id}}^* f_{\mathrm{tr}} e_{\mathrm{id}} = 0$, hence $x = 0$; `pairing_kernel_trivial`).
   - Thus over a finite local extension $R \to R_2$, $Q_\eta$ arises from a principal polarisation $(G_{2,\eta}, \mathcal{L}_{A_2})$ (`exists_finite_extension_mumford_bundle_polarisation`), which extends across $G$ (`exists_finiteExtension_symmBundle_extension_on_factor`) and over a further finite extension $R_9$ acquires an even symmetric cubical structure $P_9$ (`EvenOn`) matching $Q$ (`exists_evenCubicalStructure_of_genericPolarisation_extension`).
   - Complete-local even-torus uniformisation (`exists_uniformisation_completeLocal_evenOnTorus`) uniformises $(A_9, G_9)$ by *some* $D'_9$; comparing biextensions via `Factor.tau` shows $D'_9$ shares the same Mumford biextension (`SamePol`) as the pullback $D_9$ of $D$ (`uniformisation_pulledBackFactor_samePolarisation`); twisting by a $2$-torsion section over a finite extension $R_9 \to R_0$ yields a uniformisation of $D_0$ (`samePolarisedData_uniformise_finite_extension`) and specialises to a dominating complete DVR trait $W$; finally, trait-to-base descent (`exists_finiteExtension_uniformisation_of_trait_unif` from `\cref{res:P9.S4.R04}`(b) Step~3) gives the desired uniformisation $U_1$ of $(A_1, G_1)$ by $D_1$ over $R_1$.

---

### 7. `P9.S4.R06` (`theorem`, `\Origin{F}`) — **Verdict: MINOR**

**Lean evidence (`PROOF-READ`):**
- `GlobalTheory.Mum.has_of_base` (`HasSemiAbelianUniformisationCompleteNormalBase.lean:1-53`)
- `GlobalTheory.Mum.has_of_subsingleton` (`HasOfSubsingleton.lean:1-41`)
- `GlobalTheory.Mum.hasFin_of_finExt` (`HasSemiAbelianUniformisationOfFiniteExtTrans.lean:75-81`)

**Issues and fixes (`MINOR`):**
1. **L213 (Rule C.1):** Replace `$f_0$` with `$\phi_0$` (`f` is globally reserved). Also concisely note how $\mathfrak{m}_R \subseteq J(R)$ gives $\bigcap_{\mathsf{e}}\mathfrak{m}_R^{\mathsf{e}+1} = 0$ (Krull intersection) and flat base change after clearing denominator $r \in R \setminus \{0\}$.

---

## Global Checks: Completeness, Rules W1--W12, Notation C.1, Level of Detail, Build
- **Completeness & file order:** All 4 blueprint units of Part IX §4 chunk 1 (`P9.S4.R01`, `P9.S4.R03`, `P9.S4.R04`, `P9.S4.R06`), plus remark `P9.S4.R03.rem` and split lemmas `P9.S4.R06.L1`--`.L3`, are present in valid file order with `\label{res:<id>}`, `\Origin{...}`, and `\Lean{...}`.
- **Zero Lean names in running prose/statements (W2 / C.1.9):** Pass; Lean identifiers occur only in `\Lean{...}` and `\LeanRef{...}`.
- **Reserved letters (C.1):** Violations at L87 (`X_o` uses `o`), L181--185 (`b_{\mathsf{e}}` uses `b`), and L213 (`f_0` uses `f`). Notice `d` in `(d,\varpi_d,w_0,\sqrt{-d})` is established host notation in `macros.tex` (`\chid`) and Part IX (`P9.S4.R11`).
- **Level-of-Detail & `\LeanRef` verification (Rule (c) & Proof Check (2)):** Every `\LeanRef` in `P9_S4_a.tex` exists in the Lean index, EXCEPT:
  - `GlobalTheory.T.lineBundleSymmetryHypothesis_generic_unitary_uniformised` (L83) is factually wrong in its `R03` proof context;
  - At least `9` `\LeanRef` pointers (`nonempty_labelled_cover_of_odd_prime` `dom=127`, `exists_sections_prescribed_reduction_finite_ext` `dom=488`, `exists_labelledCover_embedding_closedFibre` `dom=691`, `exists_smooth_model_near_closedFibre_embedding` `dom=257`, `semiAbelian_descends_of_closedFibre_embedding` `dom=388`, `descend_of_near` `dom=207`, `uniformised_semiAbelian_galois_descent` `dom=380`, `tens_pelOK` `dom=249`, `mumford_formalEndomorphism_algebraic` `dom=380`, `semiabelian_uniformization_linear_action_transfer` `dom=457`) concealed substantial non-routine real arguments (`dom = 127..691`) as routine steps. After repair, all real arguments will be written out / sketched accurately on the page, and `\LeanRef` pointers will be restricted strictly to genuine routine verifications / bookkeeping whose `sig` and proof body confirm no hidden real argument (plus remark pointers in `R03.rem`).
- **Build (`P9_S4_a_ref`):** Compiles (`14` pp, `0` undefined control sequences, `6` external Appendix A refs to `A.9.7`/`A.9.8`), with `1` overfull hbox (`38.77pt` at L75) to fix.
