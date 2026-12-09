# Independent Blind-Unfolding Pass 3 Referee Report: `P6_S6_b`

- **Section file:** `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex`
- **Blind unfolding notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S6_b/blind_lean_notes.md` (228,043 bytes; written strictly before reading `P6_S6_b.tex`, `closure/P6_S6_b.closure.md`, or `CLOSURE (PASS 3)` of `P6_S6_b.evidence.md`)
- **Mechanical integrity check (`before_pass3/P6_S6_b.tex` vs repaired `P6_S6_b.tex`):** 0 deleted non-Ledger labels (only `res:P6.S6.R10c.Ledger` deleted; 0 references in non-generated sections), 0 lost `\Origin`/`\Lean` lines, Ledger remarks `2 -> 0`, `build_section.py --name P6_S6_b_g` compiles cleanly (`pages=58`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` non-ASCII characters in `P6_S6_b.tex`, `267/267` unique `\LeanRef`s verified in Lean).
- **Pre-repair audit totals (describing the closer's Pass 3 output BEFORE referee repair):** `results_audited=15` (`EXACT=7`, `DEVIATION=4`, `WRONG=4`, `NOT CHECKED=0`), `blockers=1`, `majors=10`, `minors=8`.
- **Post-repair status:** `statements_corrected=10`, `proofs_repaired=11`, `needs_proof_repair=[]`, `ledger_remarks_after=0`, `still_open=[]`.

## STATEMENT AUDIT

Verdicts below describe the closer's Pass 3 statements **before** referee repair, compared clause by clause against `blind_lean_notes.md` and verbatim `rhq.py` output.

### 1. `res:P6.S6.R10b.D2` (`GlobalTheory.Grid.GridPre`) — **WRONG** (repaired in place)
Four discrepancies against Lean:
1. **(b) Splitting condition:** Closer wrote "$w_0\mid q_0$ and $w_0$ splits completely in $E/\Q$". In Lean, `PlaceDat.Is.split` requires `Formalism.L2.Host.SplitsCompletely {Z.w0}`, which states that the **rational prime $q_0$** splits completely in $E/\Q$:
```lean
[def] Formalism.L2.Host.SplitsCompletely  (Formalism/LocalToGlobal/UnitaryNorms/CharHost.lean:85-88, dom=1)
    85| def SplitsCompletely (Q : Finset (HeightOneSpectrum (𝓞 H.E))) : Prop :=
    86|   ∀ v ∈ Q, ∀ p : ℕ, p.Prime → OverP H p v → ∀ v' : HeightOneSpectrum (𝓞 H.E), OverP H p v' →
    87|     Ideal.absNorm v'.asIdeal = p ∧ ((p : ℕ) : 𝓞 H.E) ∉ v'.asIdeal ^ 2
```
2. **(c)(2) Arrow admissibility (`ArrS.Is`, `ArrT.Is`, `IsVacO`, `IsItW`/`IsIntw`):** Closer wrote only "`vac` is a non-zero Fock vacuum at every $\tau\in\Pl$ for the frames of $\mathsf S,\mathsf T$", omitting four clauses of `IsVacO` (`IsStdChar D ψ (-1)`, `IsInfFam θ`, theta function + lattice vacuum `IsLatVac` under $\Hom(\Lambda_{\mathsf S},\Lambda_{\mathsf T})$, unit $L^2$-norm `nrm2 = 1`) and omitting `It ≠ 0` and tensor-norm boundedness `bdd` from `IsItW`/`IsIntw`:
```lean
[def] Formalism.IndefR.Datum.IsVacO  (Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean:223-228, dom=1)
   223| def IsVacO (ψ : AddChar (AF D.host.F) ℂ) (θ : InfFam D) (S T : HSp D)
   224|     (sS : D.what₂.Tau → Matrix (Fin S.rank) (Fin S.rank) ℂ) (sT : D.what₂.Tau → Matrix (Fin T.rank) (Fin T.rank) ℂ)
   225|     (LS : Set (Fin S.rank → D.host.E)) (LT : Set (Fin T.rank → D.host.E)) (f : WO S T → ℂ) : Prop :=
   226|   IsStdChar D ψ (-1) ∧ IsVacuum (IsThetaFunO ψ S T) (heisO ψ S T) (ratL T S) θ (fun τ => cplxO (sS τ) (sT τ))
   227|     (latO S T LS LT fun _ => True) f
```
3. **(c)(3) Orthogonal extension lattice clause:** Closer wrote direct sum $\Lambda_{\mathsf B}=\iota(\Lambda_{\mathsf A})\oplus\bigoplus_{0\le p<c}\mathfrak b_pa_p$, whereas Lean asserts only equality as a sum (directness is not asserted for arbitrary $g$):
```lean
[structure] GlobalTheory.Grid.HermitianOrthogonalExtensionData.Is  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/HermitianOrthogonalExtensionData.lean:453-464, outside-cone)
   453| structure HermitianOrthogonalExtensionData.Is {A B : Node D} {c : ℕ} (d : HermitianOrthogonalExtensionData A B c) (g : Fin c → Fin c → D.host.E) (𝔟 : Fin c → FrId D) : Prop where
   455|   isom : Formalism.BasicNotions.HSpace.IsIsomEmb A.V B.V d.ι
   457|   orth : ∀ x p, B.V.hD (d.ι x) (d.a p) = 0
   459|   gram : ∀ p q, B.V.hD (d.a p) (d.a q) = g p q
   461|   rank : A.V.rank + c = B.V.rank
   463|   lat : ∀ y, B.InLat y ↔ ∃ x, A.InLat x ∧ ∃ t : Fin c → D.host.E, (∀ p, t p ∈ 𝔟 p) ∧ y = d.ι x + ∑ p, t p • d.a p
```
4. **(c)(4) Coset quotient:** Closer wrote "of the **dual** matrix lattice modulo $I$". In Lean, `Coset` and `frMapO` are the **framed matrix lattice** $\Hom(\Lambda_{\mathsf S},\Lambda_{\mathsf T})$ (in frames $\beta_{\mathsf S},\beta_{\mathsf T}$) modulo $I$:
```lean
[abbrev] GlobalTheory.Grid.Coset  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/HermitianOrthogonalExtensionData.lean:269-270, dom=1)
   269| abbrev Coset (I : Ideal (𝓞 D.host.E)) : Type := Matrix (Fin T.V.rank) (Fin S.V.rank) (𝓞 D.host.E ⧸ I)
```
All numerical formulas in `D2(a)`, all 13 fields of `PlaceDat.Is`, all 7 fields of `IsGridPlaceAuxiliaryHeckeCharacter`, and all 5 axiom packages of `GridPre.Is` match Lean. **Repaired in place.**

### 2. `res:P6.S6.R10b.L16` (`GlobalTheory.T.contragredientThetaParams_addBlockArrow`) — **EXACT**
All four clauses (a)--(d) match `contragredientThetaParams_{addBlockArrow, removeBlockArrow, columnArrows, lastRowArrows}` and `PairPar` of `res:P6.S9.R06.L15` exactly. (Proof Step 1 contained a `major` error; see `## PROOF REVIEW`.)

### 3. `res:P6.S6.R10b.L17` (`GlobalTheory.RealPlaceTheta.exists_record_theta_all`) — **WRONG** (repaired in place)
Part (a) matches `exists_record_theta_all` and `ArchimedeanRallisFourth`. Part (b) relied on an undefined forward phrase ("the three clauses of the archimedean Rallis package for $(\mathbf P_S,\mathbf P_T,c_S,c_T)$: *(line)*, *(down)*, and *(no lower occurrence)*", only defined later in `L10` proof), hid the cross-shifted dual parameter convention of `RulePar`, omitted **unitarity** of $\mathcal N$ in `ARiiiDown` (`MM : UGKMod p q`), and omitted $i\le\min(s^+,s^-)$ in `NoLow`:
```lean
[def] GlobalTheory.PairLift.RulePar  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:32-36, dom=2)
    32| def RulePar (X : ProvA) (S S' : SPar) (aS aT : ℚ) : Prop :=
    33|   ∃ (p q r s : ℕ) (l₁ l₂ l₁' l₂' : List ℚ), l₁.length = p ∧ l₂.length = q ∧ l₁'.length = r ∧ l₂'.length = s ∧
    34|     Rule X (ofBlocks l₁ l₂ : Ix p q → ℚ) (ofBlocks l₁' l₂' : Ix r s → ℚ) ∧
    35|     S = dualPar (signed l₁ l₂ aT) ∧ S' = dualPar (signed l₁' l₂' aS)

[def] Formalism.MainNotions.SchurIrreducible.ARiiiDown  (Formalism/SharpRestriction/Divisibility/SchurIrreducible.lean:302-312, dom=1)
   302| def ARiiiDown {p q r s : ℕ} (lam : Ix p q → ℚ) (lam' : Ix r s → ℚ) : Prop :=
   303|   ∀ (MM : UGKMod p q) (f : Pol p q r s →ₗ[ℂ] TensorProduct ℂ MM.M.V (X.ds r s lam').HK.V), ...

[def] GlobalTheory.PairLift.NoLow  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:18-22, dom=1)
    18| def NoLow (X : ProvA) (p q : ℕ) {r s : ℕ} (lam' : Ix r s → ℚ) : Prop :=
    19|   ∀ i : ℕ, 1 ≤ i → i ≤ p → i ≤ q → ∀ (MM : GKMod (p - i) (q - i))
    20|     (f : Pol (p - i) (q - i) r s →ₗ[ℂ] TensorProduct ℂ MM.V (X.ds r s lam').HK.V),
    21|     Formalism.BasicNotions.TH.IsIntw (X.fock (p - i) (q - i) r s) MM (X.ds r s lam').HK f → f = 0
```
**Repaired in place** (explicitly stating `RulePar`, the three clauses, unitary $\mathcal N$, and $1\le i\le\min(s^+,s^-)$).

### 4. `res:P6.S6.R10b.L10` (`GlobalTheory.PairLift.RuleLift.exists_local`, `reported_only`) — **DEVIATION**
Statement unchanged from Pass 2: specializes `RuleLift.exists_local` from arbitrary `RulePar` to arrows of a grid and bundles `(AR1)` (`LowerMembersRule.pairing_eq_zero`) and existence of exponents; true and proved. Retained intact for downstream compatibility (`L15`); its proof Step 2 was repaired (unitary $\mathcal N$ and $1\le i\le\min(s^+,s^-)$).

### 5. `res:P6.S6.R10b.L18` (`GlobalTheory.GridJoin.exists_gridPre`) — **EXACT**
All hypotheses and matching clauses (`Match = SpMatch ∧ ArrAgree`) match `exists_gridPre`. Minor wording clarification applied in (i) ("ambient base-lattice replacement off row 0" for `SameSp`/`reLat`). (Proof Step 4 had a `major` inaccuracy; repaired.)

### 6. `res:P6.S6.R10b.L19` (`GlobalTheory.RightArrowCusp.lift_right_of_smooth`) — **EXACT**
Parts (a) and (b)(i)--(iii) match `lift_right_of_smooth`, `ga_eq_of_match`, `isCuspTyped_testGrid_iff_sender_grid_conj`, `thetaKernel_downward_testGrid_eq_sender_grid`, `testGrid_measure_domain_downward_eq_sender`. Minor clarification of swapped `(h,g)` vs `(g,h)` arguments applied in (b)(ii). (Proof (b)(iii) had a `major` factual error; repaired.)

### 7. `res:P6.S6.R10b` (`GlobalTheory.T.cuspidal_lift_smooth_at_cusps`, `reported_only`) — **EXACT**
Matches `cuspidal_lift_smooth_at_cusps` (proved stronger form discharging `LiftsCuspidal` via `L15`) and `cuspStep_of_large_flipRun` as (b).

### 8. `res:P6.S6.R10c.L1` (`GlobalTheory.FunObj.GridChoice.sumOK_classes`) — **WRONG** (repaired in place)
Clause (c) falsely and self-contradictorily claimed that the weights of $V^{\rm top}_m$ and $V_{m,m}$ **strictly interlace** AND **have the same minimum entry**. In Lean (`weights_top_grid`, `Interlace`, `SameShift`), the Harish-Chandra parameters `weightX m` (min $-e_m(\tau)-t/2$) and `entries(parD m m)` (min $-e_m(\tau)-t/2+1/2$) strictly interlace, so after the $\rho$-shift the dominant weight `wt G (.top m) τ` and listed dominant weight `listedWt G (.grid m m) τ` **weakly interlace** and share the same minimum entry (`detShift`):
```lean
[theorem] GlobalTheory.WtInterlaceC.weights_top_grid  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/OnePowNotMemHeightOneAsIdeal.lean:643-670, dom=34)
   643| theorem weights_top_grid : ∀ {D : D7} {T : Type} {L : LevCh D T} {sc : Consts} (G : GridData L sc) (τ : D.what₂.Tau),
   644|     Formalism.L2.Col.Br.Interlace G.sp.topDec.rank.symm (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ) ∧
   645|       Formalism.L2.Col.Br.SameShift (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ)

[def] Formalism.L2.Col.Br.Interlace  (Formalism/LocalToGlobal/Columns/FiniteSumNonzeroLargeDepth.lean:44-45, dom=1)
    44| def Interlace : Prop := ∀ i, 0 ≤ aBr hN lam sg i ∧ 0 ≤ bBr hN lam sg i

[def] Formalism.L2.Col.Br.SameShift  (Formalism/LocalToGlobal/Columns/FiniteSumNonzeroLargeDepth.lean:46-47, dom=1)
    46| def SameShift : Prop := sg.detShift = lam.detShift
```
Also minor terminology clash in preamble ("grid datum $\Phi$ of $G$" -> "datum $\Phi$ of $G$"). **Repaired in place.**

### 9. `res:P6.S6.R10c.L2` (`GlobalTheory.FunObj.GridChoice.sumOK_flat_fin_ex`) — **DEVIATION** (repaired in place)
Part (c) stated the weaker `sumOK_ex` ($\beta\in\mathrm{supp}(\mu,\Phi)$, existence of an expansion) rather than the third conjunct of the first root `sumOK_flat_fin_ex` (every $\beta$, existence of a coset expansion), and bundled `flatIntegrable_aaVac_of_conductor` as (d). **Strengthened in place** to state existence of a coset expansion for every unfolding datum $\beta$ (and hence an expansion for every $\beta\in\mathrm{supp}(\mu,\Phi)$).

### 10. `res:P6.S6.R10c.L3` (`GlobalTheory.RowTest.SumRat.vK_mem`) — **EXACT**
Matches `GlobalTheory.RowTest.SumRat.vK_mem` and the eight clauses of `FieldOK` (`NumbersIn`).

### 11. `res:P6.S6.R10c.L4` (`GlobalTheory.T.square_convolution_estimate`) — **DEVIATION** (repaired in place)
Forward-cited "the three grid-square hypotheses of `\cref{res:P6.S6.R10c}~(c)`" and used `z\ast\kappa_{\rm small}` before `\ast` was defined at line 1392. (Omitting `res:P4.S7.R19` is a correctly proved stronger form, since `small_convolution_exists_integrable_translates` uses only `hK.1` from `res:P4.S7.R18`.) **Repaired in place** by stating the three grid-square hypotheses directly and defining $(z\ast\phi)(u)=\sum_\varkappa z(\varkappa)\phi(u\varkappa)$ via `res:P6.S6.R08.D6(b)`. (Proof (b) had a `major` factual error; repaired.)

### 12. `res:P6.S6.R10c.L5` (`GlobalTheory.T.dominant_term_ne_zero`) — **DEVIATION** (repaired in place)
Omitted "of depth $n(w)$" for natural data $\Phi(w)$ (`IsNatDatum (unifAt w) (n w) (Φ w)`) and forward-cited `\cref{res:P6.S6.R10c}~(c)`:
```lean
[theorem] GlobalTheory.BigNZ.large_term_nonzero  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/DominantTermNeZero.lean:17-26, dom=3)
    17| theorem large_term_nonzero : _root_.GlobalTheory.FunPr.ThetaLocalInputs → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.ThetaIntegralsAgree → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.LocalMatching → GlobalTheory.SquareSt.WeilConvergence → GlobalTheory.SquareSt.LocalMatching → GlobalTheory.SquareSt.ThetaIntegralsAgree → Big fun ch => ∀ i j t, ∃ M : Vol ch.G, M.Is t ∧ ∃ a τ τ' n Φ,
    18|     (∀ w ∈ locPl ch.G t, depthAt ch.G w ≤ n w ∧ IsNatDatum (unifAt w) (n w) (Φ w)) ∧ HasFlip ch.S.B t ch.rm i j n Φ τ τ' ∧
    19|     ∃ g g₁, ∫ u in M.fd _, kerBig ch.W (tensT ch.W a τ) g g₁ u ∂M.ν _ ≠ 0
```
**Repaired in place** (added "of depth $n(w)$" citing `res:P6.S6.R08.D6(c)` and referenced `res:P6.S6.R10c.L4`). (Proof had a `blocker`; completely rewritten.)

### 13. `res:P6.S6.R10c.L6` (`GlobalTheory.T.twist_row_lift_exists`) — **WRONG** (repaired in place)
Part (b) omitted the essential step-convergence and listed-cusp-form-preservation hypothesis on arrows $X_{i,0}$ of $\mathcal G'$ (required by `GlobalTheory.RowLift.row_induction`, without which (b) is false as stated):
```lean
[theorem] GlobalTheory.RowLift.row_induction  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsAutFunOfMemCusp.lean:31-41, dom=1)
    31| theorem row_induction {L : LevCh D T} {sc : Consts} {G : GridData L sc} (W : G.Weil) (M : Vol G)
    32|     (C : ∀ i, Set (Fn G (.grid i 0))) : ∀ (n : ℕ) (f : ∀ i : Fin n, Sch G (.right (i : ℕ) 0)),
    33|     (∀ (i : Fin n) F, F ∈ C i → LiftConv W M (.right (i : ℕ) 0) (f i) F ∧
    34|       liftA W M (.right (i : ℕ) 0) (f i) F ∈ C ((i : ℕ) + 1)) →
    35|     ∀ F ∈ C 0, PathConv W M (rowPath T 0 n) (rowFam 0 n f) F ∧ liftP W M (rowPath T 0 n) (rowFam 0 n f) F ∈ C n
```
Also: title and (a) used "Row-$0$" / "row-$0$ datum" for column $0$, clashing with `D2` where row $0$ is $i=0$; and (c) wrote $B^+(\langle\xi,\Psi\rangle,F)$ instead of $B^+(\langle\xi,\mathrm{ext}^+\Psi\rangle,F)$. **All three repaired in place.**

### 14. `res:P6.S6.R10c.L7` (`ThetaProjectionIdempotent.CompanionTheory.Member.ThetaDownProjection.thDn_act`) — **EXACT**
Matches `thDn_act` (using `Core` and `CuspRapidDecay`) and `heckeProjector_idempotent_compositeLift` (using `Core`). Minor notation alignment applied (`\theta_\downarrow = \mathrm{thDn}_\mu`, `e_\Gamma(g)` matching `P6_S6_a`).

### 15. `res:P6.S6.R10c` (`GlobalTheory.RowTest.sumRatK_of_sumOKK`, `reported_only`) — **EXACT**
Matches `sumRatK_of_sumOKK` (part (b)) and sibling `RowClaim` theorems (parts (a), (c), (d), (e)).

---

## PROOF REVIEW

All 109 Pass 3 `\LeanRef`s (and all 267 unique `\LeanRef`s in the final file) were checked against the Lean database (`0` missing declarations), and high-`dom` proof bodies were inspected line by line against `P6_S6_b.tex`. Findings below describe the closer's Pass 3 text **before** referee repair; every `blocker`, `major`, and `minor` was genuinely repaired in place (no disguised outlines remain).

### Blockers (1 — repaired)
1. **`res:P6.S6.R10c.L5` (Proof Steps 1--4):** Broken proof + disguised outline.
   - **Step 1** falsely cited "square local matching and square agreement of theta integrals (Theorem~K on the square)" and claimed $c\ne0$ relates $I(\omega,f\otimes\varphi)$ to the admissible functional $l$. In Lean, `BigNZ.large_term_nonzero` discards all three `SquareSt` hypotheses (`intro hP hK hLM _ _ _`) and applies **row local matching** (`res:P4.S6.R07`) and **Theorem~K** (`res:P4.S7.R18`: `OneConst` + `Coinv`), where $c\ne0$ relates $I(\omega,\Phi)$ to $I(\omega',\Phi')$ on matched pairs, while continuity of $l\circ\omega(1,x)$ (`l Φ = G.M.I om Φ 1`) along approximating sequences rules out $I(\omega,f\otimes\varphi)\equiv 0$ (verbatim `BigNZ.exists_I_ne_zero`, lines 196--222).
   - **Step 2** conflated the existentially chosen local depth parameter $m_0$ (from `schwartzBruhat_blockScaled_hasLatticeDepth`) with the global grid dimension $m$ (writing $n(w)\ge\max(\mathrm{depth}(w),2m)$) and omitted the explicit block scaling $K_1=\varpi_v^{m_0}I$, $K_2=\varpi_v^{-m_0}I$, inverse partial Fourier construction of $\Phi(w)$, and lifting to local block unitary elements $\mathrm{blk}(g_1,g_2)$ (`MixCompare.mixed_compare`, `PureMatch.exists_depth_bigP_eq_smallP`, `PureMatch.pure_match`).
   - **Step 3** omitted the Heisenberg-stable box-graph propagation from the scaled vacuum via local Schr\"odinger irreducibility (`BigDat.exists_gauss_datum`, `InductLagr.rel_of_vac`) and termwise Heisenberg differentiation of the theta series (`BigNZ.DatRealStable.datum_stable`).
   - **Step 4** omitted the seesaw kernel identification (`BigKernel.kerBig_eq_theta`).
   - **Repair:** Rewrote Steps 1--4 faithfully from Lean with every intermediate argument on the page.

### Majors (10 — all repaired)
1. **`res:P6.S6.R10b.D2` statement:** Four Lean-faithfulness defects (see Statement Audit #1). Repaired.
2. **`res:P6.S6.R10b.L16` proof Step 1:** Falsely described `partner` as flipping signs only on "the opposite side of $b$" and shifting "according to the parity of $d$". Verbatim Lean:
```lean
[def] GlobalTheory.PairLift.partner  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:46-48, dom=1)
    46| def partner (t : ℕ) (b : Bool) (c c' : ℚ) (P : SPar) : SPar :=
    47|   (P.image fun x => (x.1 - c + c', if x.1 < c then !x.2 else x.2)) ∪ (TPar.block c' t).image fun x => (x, b)
```
   Repaired to: shift every entry by $c'-c$, flip signs of **all** entries $<c$, insert $\mathrm{block}(c',d)$ with sign $b$.
3. **`res:P6.S6.R10b.L17` statement (b):** Undefined forward phrase, hidden `RulePar` convention, missing unitarity of $\mathcal N$ in `ARiiiDown`, missing $i\le\min(s^+,s^-)$ in `NoLow`. Repaired.
4. **`res:P6.S6.R10b.L10` proof Step 2:** Same missing unitarity of $\mathcal N$ in *(down)* and missing $i\le\min(s^+,s^-)$ in *(no lower occurrence)*. Repaired.
5. **`res:P6.S6.R10b.L18` proof Step 4:** Claimed `L16` + `exists_locIt` were used for `(dn)` whereas `DownArrow.down_intertwiner_adj` transports to the reversed pair with negated exponent (`realIntertwiner_downArrow_transport_adjoint`) and uses `gridColumnParameters_negated_dataAR_pair` (without `(Sz)`) plus `realIntertwiner_adjoint_smoothValues`; omitted negated-space transfer (`exists_discreteSeriesModel_negSpace_transfer`) for `(X)`, local compact Howe duality (`exists_howeDuality_intertwiner_unitaryPair_local`) for `(col)`, and CRT matching of prime-power coset indicators (`exists_gridCosetData_eq_weilCosetVectors`) for `vC`. Repaired with exact `\LeanRef`s.
6. **`res:P6.S6.R10b.L19` proof (b)(iii):** Falsely stated that both Haar measures are level-normalised for "the principal congruence level of $V_{i,j+1}$". In `GridMeasDown.meas_down`, for $i=0$ the common open compact level subgroup is the **flag level** of $Y_{j+1}$ ($j+1<m$) or $X'$ ($j+1=m$), and for $i\ge 1$ it is the integral lattice stabiliser $\mathrm{princ}_{V_{i,j+1}}(\cO_E)$; in both cases `MeasDef` ($j+1\ge m-1$) or `MeasFD` ($j+1<m-1$) normalisation gives equality of measures (`isMeasLevW_unique`). Repaired.
7. **`res:P6.S6.R10c.L1` statement (c) & proof (c):** Self-contradictory "strictly interlace and have the same minimum entry", and false calculation claiming `parD(m,m)` and `wt_{X'}(m)` share minimum $-e_m(\tau)-t/2$ (in fact `parD(m,m)` has minimum $-e_m(\tau)-t/2+1/2$, and passing from Harish-Chandra parameters of ranks $n+1$ and $n$ to dominant weights shifts by $n/2$ vs $(n-1)/2$, giving weak interlacing and equal minimum $-e_m(\tau)-t/2+n/2$). Repaired.
8. **`res:P6.S6.R10c.L1` proof (e)(ii):** Cited wrong `\LeanRef{GlobalTheory.T.isIdemSum_places_unique}` (which proves $P=P'$ from same $e$) for uniqueness of $e$ given $P$, instead of `GlobalTheory.BaseKernelUniq.idemSum_unique`:
```lean
[theorem] GlobalTheory.T.isIdemSum_places_unique  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsIdemSumPlacesUniqueStatement.lean:16-18, dom=4)
    16| theorem _root_.GlobalTheory.T.isIdemSum_places_unique : ∀ (D : D7) (e : AE D) (P P' : Finset (Pl D.host.E)), IsIdemSum e P → IsIdemSum e P' → P = P'

[theorem] GlobalTheory.BaseKernelUniq.idemSum_unique  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/BaseThetaKernelSeriesUnique.lean:38-43, dom=1)
    38| theorem idemSum_unique (V : HSp D) {e e' : AE D} {P : Finset (Pl D.host.E)} (h : IsIdemSum e P)
    39|     (h' : IsIdemSum e' P) : e = e'
```
   Repaired.
9. **`res:P6.S6.R10c.L4` proof (b):** Three linked factual errors against `SmallConv.small_convolution_exists_integrable_translates` and `res:P6.S7.R13.L8`: (i) called $\Phi$ a Schwartz function on the **big-route** dual pair instead of the **small-route** dual pair $(V',W)$; (ii) wrote $\bar u$ instead of $a(u)$; (iii) invoked left invariance in $u\in G_{V_{i,j}}(\Ep)$ instead of $g'\in G_{V_{i,j+1}}(\Ep)$ (whereas $N=0$ in Theorem~K kills $\operatorname{ht}(a(u))^0=1$ and left invariance in $g'$ bounds $\operatorname{ht}(\gamma g')\le2\operatorname{ht}^\flat(g')$). Repaired.
10. **`res:P6.S6.R10c.L6` statement (b), (c) & proof (b):** Omitted essential step-convergence/listed-preservation hypothesis on arrows $X_{i,0}$ of $\mathcal G'$ in (b), and omitted `\mathrm{ext}^+` in $B^+(\langle\xi,\mathrm{ext}^+\Psi\rangle,F)$ in (c). Repaired.

### Minors (8 — all repaired)
1. `res:P6.S6.R10b.L18` statement (i): clarified "ambient base-lattice replacement off row 0".
2. `res:P6.S6.R10b.L19` statement (b)(ii): made swapped $(h,g)$ vs $(g,h)$ argument order explicit.
3. `res:P6.S6.R10c.L1` preamble & proof (b): "grid datum $\Phi$ of $G$" -> "datum $\Phi$ of $G$"; "orthogonal complements" -> "linear complements" (`Submodule.exists_isCompl`) + jet weight shift (`jet_weight`).
4. `res:P6.S6.R10c.L2` statement (c) & proof (b): strengthened (c) to coset expansion for every $\beta$; sharpened (b) induction step ($j=0$ fixed, $j<m-2$ variable shifts with $\psi_w\ne1$ + block-row factorisation `exists_rowR_mul`).
5. `res:P6.S6.R10c.L3` proof Step 2: added explicit additive-congruence-coset partition and vanishing on singular cosets since $\nu$ is ramified (`glOrbitIntegral_depthDatum_mem_subfield`).
6. `res:P6.S6.R10c.L4` & `res:P6.S6.R10c.L5` statements: eliminated forward citations to `res:P6.S6.R10c(c)`, defined `\ast` in `L4`, added "of depth $n(w)$" for $\Phi(w)$ in `L5`.
7. `res:P6.S6.R10c.L6` title & (a): replaced "Row-$0$" / "row-$0$ datum" with "Column-$0$" / "height-$0$ row-path datum" to avoid clashing with `D2`.
8. `res:P6.S6.R10c.L7` statement & proof (a): aligned notation with `P6_S6_a` ($\theta_\downarrow=\mathrm{thDn}_\mu$, $e_\Gamma(g)$) and unpacked the three-step proof of `StepVecLaw.step_law`/`StepLaw.last_step_law` (`weilAction_vacuum_eq_residueDetChar_of_frameStabilizer`).

---

## LEDGER REMARKS

- **`res:P6.S6.R10b.Ledger` (retained as `[Note]`):** Verified legitimate. All three former open items (`D2`, `L10` Steps 1--2 via `L16`+`L17`, and grid realisation/transfer via `L18`+`L19`) are now genuinely proved on the page after referee repair, with no disguised outlines. Preserving the label satisfies the cross-file reference in `P6_S7_b.tex`.
- **`res:P6.S6.R10b.Inputs`:** Verified accurate.
- **`res:P6.S6.R10b.AssemblyLedger`:** Verified accurate.
- **`res:P6.S6.R10c.Ledger` (deleted):** Verified legitimate. All five former open items of `res:P6.S6.R10c` (`SumOK`, `SumRat`, `ConstNZ`, `ConvK`, `ProjAt`) are now genuinely proved on the page via `R10c.L1`--`R10c.L7` after referee repair (in particular after repairing the `blocker` in `R10c.L5` and the `major` errors in `R10c.L1`, `R10c.L4`, `R10c.L6`). Cross-file grep confirmed 0 references to `res:P6.S6.R10c.Ledger` in non-generated sections (only generated `P16_S15.tex`).
- **Remaining `[Ledger]` remarks in `P6_S6_b.tex` after repair:** `0`.

---

## CHANGED OR ADDED RESULTS

All 18 items from the Pass 3 diff (15 numbered results + 3 changed remarks):
1. `res:P6.S6.R10b.D2` (added, definition) — pre-repair: `WRONG`; repaired.
2. `res:P6.S6.R10b.L16` (added, lemma) — pre-repair: `EXACT` (proof Step 1 `major` repaired).
3. `res:P6.S6.R10b.L17` (added, lemma) — pre-repair: `WRONG`; repaired.
4. `res:P6.S6.R10b.L10` (reported_only, lemma) — pre-repair: `DEVIATION` (unchanged statement; proof Step 2 `major` repaired).
5. `res:P6.S6.R10b.L18` (added, lemma) — pre-repair: `EXACT` (statement (i) minor + proof Step 4 `major` repaired).
6. `res:P6.S6.R10b.L19` (added, lemma) — pre-repair: `EXACT` (statement (b)(ii) minor + proof (b)(iii) `major` repaired).
7. `res:P6.S6.R10b.Ledger` (changed, remark `[Note]`) — verified.
8. `res:P6.S6.R10b` (reported_only, proposition) — pre-repair: `EXACT`.
9. `res:P6.S6.R10b.Inputs` (changed, remark) — verified.
10. `res:P6.S6.R10b.AssemblyLedger` (changed, remark) — verified.
11. `res:P6.S6.R10c.L1` (added, lemma) — pre-repair: `WRONG`; statement + proof repaired.
12. `res:P6.S6.R10c.L2` (added, lemma) — pre-repair: `DEVIATION`; statement + proof repaired.
13. `res:P6.S6.R10c.L3` (added, lemma) — pre-repair: `EXACT` (proof Step 2 minor sharpened).
14. `res:P6.S6.R10c.L4` (added, lemma) — pre-repair: `DEVIATION`; statement + proof (b) `major` repaired.
15. `res:P6.S6.R10c.L5` (added, lemma) — pre-repair: `DEVIATION`; statement + proof `blocker` repaired.
16. `res:P6.S6.R10c.L6` (added, lemma) — pre-repair: `WRONG`; statement + proof repaired.
17. `res:P6.S6.R10c.L7` (added, lemma) — pre-repair: `EXACT` (minor notation + proof (a) sharpened).
18. `res:P6.S6.R10c` (reported_only, lemma) — pre-repair: `EXACT`.

---

## CHANGED BY THE REFEREE

13 units edited in `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex`:
- `res:P6.S6.R10b.D2` (statement: 4 Lean-faithfulness repairs)
- `res:P6.S6.R10b.L16` (proof Step 1: exact `partner` definition)
- `res:P6.S6.R10b.L17` (statement (b): explicit `RulePar`, archimedean Rallis package, unitary $\mathcal N$, $1\le i\le\min(s^+,s^-)$)
- `res:P6.S6.R10b.L10` (proof Step 2: unitary $\mathcal N$, $1\le i\le\min(s^+,s^-)$)
- `res:P6.S6.R10b.L18` (statement (i) base-lattice clarification; proof Step 4 exact intertwiner & CRT coset constructions)
- `res:P6.S6.R10b.L19` (statement (b)(ii) argument order; proof (b)(iii) flag level vs integral lattice stabiliser)
- `res:P6.S6.R10c.L1` (statement preamble & (c) weak interlacing of `wt` and `listedWt`; proof (b) linear complements, (c) exact min entries + $\rho$-shift, (e)(ii) `idemSum_unique`)
- `res:P6.S6.R10c.L2` (statement (c) coset expansion for every $\beta$; proof (b) induction step with $\psi_w\ne1$ shifts + block-row factorisation)
- `res:P6.S6.R10c.L3` (proof Step 2 additive-coset vanishing on singular cosets for `glOrbitIntegral_depthDatum_mem_subfield`)
- `res:P6.S6.R10c.L4` (statement: inline square hypotheses + `\ast` definition; proof (b): small-route dual pair, $a(u)$, left invariance in $g'$)
- `res:P6.S6.R10c.L5` (statement: depth $n(w)$, no forward cite; proof Steps 1--4 rewritten faithfully from Lean)
- `res:P6.S6.R10c.L6` (title & (a) Column-$0$ / height-$0$ row-path terminology; (b) added missing step hypothesis on $X_{i,0}$; (c) `\mathrm{ext}^+\Psi`; proof (b)-(c) aligned)
- `res:P6.S6.R10c.L7` (statement: `\theta_\downarrow=\mathrm{thDn}_\mu`, `e_\Gamma(g)`; proof (a): 3-step mechanism of `StepVecLaw.step_law`/`StepLaw.last_step_law`)

---

## REQUESTS TO OTHER FILES

None. (Note: the generated summary file `P16_S15.tex` references `res:P6.S6.R10c.Ledger` and will update automatically upon regeneration; no hand-authored section file references it.)
