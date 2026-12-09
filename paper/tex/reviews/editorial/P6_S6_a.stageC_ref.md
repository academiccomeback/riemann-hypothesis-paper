# Stage C Blind-Unfolding Referee Report: `P6_S6_a`

Independent blind-unfolding referee audit of the Stage C edits to `paper/tex/sections/P6_S6_a.tex`.
Blind Lean unfolding notes written prior to reading `P6_S6_a.tex`, `P6_S6_a.stageC.md`, or `P6_S6_a.evidence.md`:
`paper/tex/build/scratch_ref_stageC_P6_S6_a/blind_lean_notes.md`.

## INTEGRITY & MECHANICAL CHECKS

- Mechanical diff check (from prompt): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines.
- All 134 Lean identifiers across the `\Lean{...}` lines of the audited numbered results (`res:P6.S6.R08.D5`: 85; `res:P6.S6.R08.L1`: 16; `res:P6.S6.R10a`: 33) verified present in the Lean SQL declaration index (0 missing).
- All `\cref`/`\eqref`/`\ref` targets in `P6_S6_a.tex` verified present in `P6_S6_a.tex` or `paper/tex/reviews/label_index.tsv` (0 missing; `res:P6.S6.R10b.D2` verified as `P6_S6_b`, definition, *The grid of a real datum*).
- Pure 7-bit ASCII (0 non-ASCII bytes) and LF-only line endings (0 CRLF sequences) verified in `P6_S6_a.tex`.

## STATEMENT AUDIT

Verdicts describe the printed Stage C text **BEFORE** referee repairs. Three numbered results/definitions (`res:P6.S6.R08.D5`, `res:P6.S6.R08.L1`, `res:P6.S6.R10a`) and two remarks (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`) were audited.
Summary on the 3 numbered results: **2 `EXACT`**, **1 `DEVIATION`**, **0 `WRONG`**, **0 `NOT CHECKED`** (0 blockers, 0 majors, 2 minors; 1 statement corrected in place, plus 1 minor wording refinement in `rem:P6.S6.R10a.ledger`).

### 1. `res:P6.S6.R08.D5` (*The local unfolding model*, definition, changed) — **DEVIATION** (minor; repaired in place)

- **First Lean root:** `GlobalTheory.FunObj.unfTerm`.
- **Stage C edit verified:** In part (e), Stage C corrected the exponent in `aa(w)` from `\floor{r(b)r'(b)/4}` to exact complex division `r(b)r'(b)/4`, matching `GlobalTheory.FunObj.aaScalar` (`InvVolConjLevelOne.lean:142-145`), `GlobalTheory.SplitFlip.apow` (`RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:13-14`, `z : ℂ`), and `GlobalTheory.FunObj.path_apow_pow` (`FlatIntegrableAaVacOfConductor.lean:88-106`, `((P b : ℕ) : ℂ) / 4`). This repair is **exact**.
- **Full blind unfolding of parts (a)–(e):** All definitions of local grids, `moveArgs_one`, `edgeFactor_one`, `squareFlip`, `fourierSum`, `invFourierSum` (including `(ψ⁻¹)(-x) = ψ(x)`), `phiA`, `latA ϖ e (blockLat ϖ e P) = blockLat ϖ e Pᶜ`, `flipTensor`, `symN`, `symR`, `symPr`, `invVol` (relative-index order verified), `Free`, `Kept`, `stepPt`, `topRank`, `colVar`, `rowVar`, `phase`, `downMap`, `fill` (transposes verified), `charFactor`, `moved`, `FlatIntegrable`, `Cosets` (`Fin (G.m - 2)`), `Reps`, `Reps.through`, `Reps.elt`, `conjLevel`, `UnfTerm`, `unfTerm`, `unfSupport`, `stair`, `TypeDatum`, `parahoric`, `parPhi`, `locGrid`, `givenLevel`, `givenDatum`, `Tflip`, `aaElt`, `aaVac`, `aaTerm`, `aaScalar` match Lean.
- **Two minor pre-existing inaccuracies caught and repaired in place:**
  1. **Totality convention of `haarVol` (preamble, line 524):** The text wrote `(with $0^{-1}=\infty^{-1}=0$)` for `haarVol(J) = \mu_{\rm Haar}(J)^{-1}\mu_{\rm Haar}`. In Lean (`T2SpaceGeneralLinearGroup.lean:186-196`), `Measure.haar J` takes values in `ℝ≥0∞` (`ENNReal`), where `0⁻¹ = ∞` and `∞⁻¹ = 0` (never triggered on open compact subgroups $J$, where $0 < \mu_{\rm Haar}(J) < \infty$). Repaired to `(in $[0,\infty]$, where $0^{-1}=\infty$ and $\infty^{-1}=0$, so $\mathrm{haarVol}(J)(J)=1$ whenever $0<\mu_{\rm Haar}(J)<\infty$)`.
  2. **Domain of `iterPhi_j` / `\varphi^{\rm st}_j` (part (c), lines 562 and 564):** The text stated `gives \mathrm{iter}_j and \mathrm{iterPhi}_j on \mathrm{Ix}_j` and `step group J^{\rm st}_j and step function \varphi^{\rm st}_j on \mathrm{Ix}_j`, whereas in Lean (`StandardOrderExtendedBasisApplyLowBlock.lean:353-368`, `ExistsGivenStageEqOne.lean:281-292`) `iter_j` / `J^{\rm st}_j` live on `\mathrm{Ix}_j` while `iterPhi_j` / `\varphi^{\rm st}_j` are functions on `M_{\mathrm{Ix}_{j+1}\times\mathrm{Ix}_j}(k)` (resp. `M_{\mathrm{Ix}_{j+1}\times\mathrm{Ix}_j}(E_w)`), with `iter_j` applying `\mu'_1,\dots,\mu'_j` and `iterPhi_j` applying `\mu'_{j+1}`. Clarified explicitly in both sentences.

### 2. `rem:P6.S6.R08.ledger` (*Note*, remark, changed) — **CLEAN** (non-Ledger remark, no Lean root)

- Verified all cross-references (`res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b), `res:P6.S6.R08.D2`–`D6`, `res:P6.S6.R08.L1`, `res:P6.S6.R10b.D2`). `res:P6.S6.R10b.D2` exists in `label_index.tsv` (`P6_S6_b`, definition, *The grid of a real datum*). No edits needed.

### 3. `res:P6.S6.R08.L1` (*The chain-vector identity*, lemma, added) — **EXACT**

- **First Lean root:** `GlobalTheory.RowTest.form_Th`.
- **Statement check:** Matches `GlobalTheory.RowTest.ChainVec.thDn_w` (part (a): `R.thDn t x d.w = d.lift t x`) and `GlobalTheory.RowTest.form_Th` / `ChainVec.rowForm_Th` (part (b): `ch.form (R.Th t x) = R.e0 (ch.cv.lift t x)`) verbatim. Hypotheses match Lean exactly (`R.IsChain`, i.e. `(C1)`--`(C11)` of `res:P6.S6.R08.D2`~(i); no unnecessary `ch.Is` or `ch.IsBase` assumed). All 16 `\Lean` names verified.

### 4. `res:P6.S6.R10a` (*Grid choices, test functionals, the four steps*, definition, changed) — **EXACT**

- **First Lean root:** `GlobalTheory.RowTest.ConvK`.
- **Statement check:** Audited all parts (a)–(f) against `ExistsMatchOver.lean`, `BplusOfEquivariant.lean`, `InvVolConjLevelOne.lean`, `FormulaAt.lean`, and `StepUnfold.lean`:
  - `ConvK` (`FConv = ThetaConv ∧ BplusConv`), `psiK`, `cTot`, `vK` (`vSum = vPair`);
  - `GridChoice.IsExpansion`, `Classes`, `invGam` (with `0^{-1} := 0`), `classSum`, `vCore` (finite-support sum `\sideset{}{'}\sum` and `Classical.epsilon` choice function), `sAA`, and all **11** fields of `GridChoice.SumOK` (`flat`, `flatA`, `fin`, `ex`, `vec`, `indep`, `cls`, `gam`, `wts`, `br`, `read`);
  - Stage C's exact-division repair `r(b)r'(b)/4` in `p_w` (part (d)) and added cross-references in part (c);
  - `FormulaAt`, `xiVals`, `oppPure`, `oppTens`, `ProjAt`, `FlipAt` (including `τi` independent of `t, Φ`, `0^{-1} := 0`), `UnfoldAt` (including `σ` depending only on `τi`), `JetsAt` (including term-volume existence and `κ` depending only on `σ`), and `StepProj`/`StepFlip`/`StepUnfold`/`StepJets`.
- Every field, quantifier order, and totality convention matches Lean verbatim.

### 5. `rem:P6.S6.R10a.ledger` (*The components of `res:P6.S6.R10a`*, remark, changed) — **CLEAN (minor wording polish)**

- Stage C addition (`The chain-vector identity ... is proved in \cref{res:P6.S6.R08.L1}`) is accurate.
- Minor pre-existing imprecision ("the eleven conditions of $\mathrm{SumOK}$ in \cref{res:P6.S6.R10a.D1}") refined to "the archimedean ingredients of $\mathrm{SumOK}$ in \cref{res:P6.S6.R10a.D1}" (since the eleven conditions themselves are listed in `res:P6.S6.R10a`~(d), while `res:P6.S6.R10a.D1` supplies their archimedean ingredients).

## PROOF REVIEW

Only one numbered item among the Stage C changes/additions carries a proof: the newly added lemma **`res:P6.S6.R08.L1`**.

- **Proof of `res:P6.S6.R08.L1`:** Completely verified against `ExistsMatchOver.lean:79-109, 252-254`, `LinksDefs.lean:630-655`, `LinksChar.lean:283-304`, `OrthogonalComplementCharacterisation.lean:44-56, 113-124`, and `ScalarOnPartsFull.lean:107-111`.
  - Sets up the recursive maps `dnVec_\ell`, `dnFun_{\mu,\ell}`, `dnFrom_{\mu,\ell}` for `0 \le \ell \le m - 1` and proves `\eqref{eq:P6S6a-dnFrom}` (`dnFrom_{\mu,\ell}(F)(dnVec_\ell(v')) = dnFun_{\mu,\ell}(F(v'))`) by induction on `\ell` using chain law `(C9)` (valid for `\ell + 1 \le m - 1 < m`).
  - Part (a) applies `(C10)` at the top step `X' \to Y_{m-1}` to identify `io_X(\mu)(F_X)(It_X(pol_X, v))` with `\phi_{m-1}` and invokes `\eqref{eq:P6S6a-dnFrom}` at `\ell = m - 1` to obtain `thDn_\mu(y)(w) = dnFun_{\mu, m-1}(\phi_{m-1}) = lift_\mu(y)`.
  - Part (b) proves the universal-property correspondence `lift(postOn(e_0)(lift^{-1}(L))) = e_0 \circ L` (checking equality on pure tensors `\bigotimes_\tau v_\tau` and extending by linearity), applies `(C11)`, and evaluates at `w` using part (a).
- **Assessment:** Genuine, self-contained, gap-free mathematical proof following the Lean proof step for step. Zero gaps, zero disguised outlines, no Ledger remark required.

## VERBATIM `rhq.py` EVIDENCE

```lean
[def] GlobalTheory.SplitFlip.haarVol  (Development/AbelianVarietyTheory/Definitions/Divisors/T2SpaceGeneralLinearGroup.lean:186-188, dom=1)
   186| def haarVol (J : Subgroup (GL n k)) : Measure (GL n k) :=
   187|   ((Measure.haar : Measure (GL n k)) J)⁻¹ • Measure.haar

[theorem] GlobalTheory.SplitFlip.isHaarMeasure_haarVol  (Development/AbelianVarietyTheory/Definitions/Divisors/T2SpaceGeneralLinearGroup.lean:193-196)
   193| theorem isHaarMeasure_haarVol {J : Subgroup (GL n k)} (ho : IsOpen (J : Set (GL n k))) (hK : J ≤ KO k n) :
   194|     (haarVol J).IsHaarMeasure :=
   195|   have h := haar_ne_zero_ne_top Measure.haar ho hK
   196|   Measure.IsHaarMeasure.smul _ (ENNReal.inv_ne_zero.2 h.2) (ENNReal.inv_ne_top.2 h.1)

[def] GlobalTheory.StepData.TypeDatum.iter / iterPhi  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/StandardOrderExtendedBasisApplyLowBlock.lean:353-368)
   353| def TypeDatum.iter (P : TypeDatum k r) (μ : ℕ → kˣ →* ℂˣ) (hμ : ∀ j, IsTame (μ j)) (j : ℕ) :
   354|     TypeDatum k (Ix r t j) :=
   355|   Nat.rec (motive := fun j => TypeDatum k (Ix r t j)) (P.reindex (ixZero r t))
   356|     (fun j Q => (Q.step t (μ (j + 1)) (hμ _)).reindex (ixSucc r t j)) j
   366| def TypeDatum.iterPhi (P : TypeDatum k r) (μ : ℕ → kˣ →* ℂˣ) (hμ : ∀ j, IsTame (μ j)) (j : ℕ) :
   367|     Matrix (Ix r t (j + 1)) (Ix r t j) k → ℂ := fun x =>
   368|   (P.iter t μ hμ j).Phi t (μ (j + 1)) (x.submatrix (ixSucc r t j) id)

[def] GlobalTheory.FunObj.stepGroup / stepFn  (Development/AbelianVarietyTheory/Definitions/Divisors/ExistsGivenStageEqOne.lean:281-292)
   281| def stepGroup (j : ℕ) : Subgroup (GL (Ix (Fin D.R.r) (Fin D.R.t) j) (Kw w)) :=
   282|   if w ∈ L.Pg then
   283|     ((TypeDatum.principal (Kw w) (Fin D.R.r)).iter (Fin D.R.t) (fun c => ((muBase L c).loc w)⁻¹) (isTame_muBase w) j).J
   284|   else if w ∈ L.Q t then (parahoric (k := Kw w) (Fin D.R.r) (Fin j × Fin D.R.t) 1 fun _ _ => rfl).J else KO (Kw w) _
   289| def stepFn (j : ℕ) : Matrix (Ix (Fin D.R.r) (Fin D.R.t) (j + 1)) (Ix (Fin D.R.r) (Fin D.R.t) j) (Kw w) → ℂ :=
   290|   if w ∈ L.Pg then
   291|     (TypeDatum.principal (Kw w) (Fin D.R.r)).iterPhi (Fin D.R.t) (fun c => ((muBase L c).loc w)⁻¹) (isTame_muBase w) j
   292|   else if w ∈ L.Q t then parPhi ((L.xiH t).loc w)⁻¹ else Set.indicator {x | IntM x} 1

[def] GlobalTheory.FunObj.unfTerm  (Development/AbelianVarietyTheory/Definitions/Divisors/FlatTensorVacuum.lean:288-293, dom=1)
   288| def unfTerm (β : Cosets hs J) : UnfTerm G where
   289|   coef := ∏ i : Fin (G.m - 2), invVol (conjLevel hs J (ρ.elt β) (j := i + 1) (by omega))
   290|   datum := flatTensor hs ψ ν (moved G keep (ρ.elt β) T)
   291|   pr _ _ hj := symPr (conjLevel hs J (ρ.elt β) hj)
   292|   row i := J (i, G.m)

[def] GlobalTheory.FunObj.aaScalar  (Development/AbelianVarietyTheory/Definitions/Divisors/InvVolConjLevelOne.lean:142-145, dom=1)
   142| def aaScalar (w : Pl D.host.E) : ℂ :=
   143|   (aaTerm W w).coef * (aaTerm W w).datum 0 0 * ((oppositePath D.R.m).map fun b =>
   144|     apow (genAt w D.host.AAbar / genAt w D.host.AA) (((bareGrid w).rank b.src * (bareGrid w).rank b.tgt : ℕ) / 4)).prod

[theorem] GlobalTheory.RowTest.form_Th  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:252-254, dom=1)
   252| theorem form_Th (h : R.IsChain) (t : T) (x : (R.HX t).H) : ch.form (R.Th t x) = R.e0 (ch.cv.lift t x) :=
   253|   ch.cv.rowForm_Th h t x

[theorem] GlobalTheory.RowTest.ChainVec.dnFrom_dnVec / thDn_w / rowForm_Th  (ExistsMatchOver.lean:94-109)
    94| theorem dnFrom_dnVec (h : R.chain_ioY) (t : T) : ∀ n, n ≤ D.R.m - 1 → ∀ (F : R.CC t n) (v : SmT (R.MY n)),
    95|     (Lift.dnFrom (R.CC t) (R.ioY t) n F).1 (d.dnVec n v) = d.dnFun t n (F.1 v)
   100| theorem thDn_w (h : R.IsChain) (t : T) (x : (R.HX t).H) : R.thDn t x d.w = d.lift t x
   104| theorem rowForm_Th (h : R.IsChain) (t : T) (x : (R.HX t).H) : rowForm R d.w (R.HE.e (R.Th t x)) = R.e0 (d.lift t x)

[def] GlobalTheory.RowTest.ConvK  (ExistsMatchOver.lean:180-181, dom=1)
   180| def ConvK (a : Fin ch.n) (u : R.HE.H) : Prop := FConv ch.W ch.M ch.ρ ch.ξ (ch.col a) (ch.Phi a) (ch.form u)

[structure] GlobalTheory.FunObj.GridChoice.SumOK  (InvVolConjLevelOne.lean:304-328, outside-cone)
   304| structure SumOK : Prop where
   306|   flat : ∀ w ∈ locPl G t, FlatIntegrable (G := locGrid G t w) one_le_sLen (psiAt W w) (unitVol w) (Tflip W S.B t Φ w)
   308|   flatA : ∀ w ∈ S.PA, FlatIntegrable (G := bareGrid w) one_le_sLen (psiAt W w) (unitVol w) (aaVac w)
   310|   fin : (S.supp t Φ).Finite
   312|   ex : ∀ β ∈ S.supp t Φ, ∃ τ, S.IsExpansion t Φ β τ
   314|   vec : ∀ β τ, S.IsExpansion t Φ β τ → ∀ d ∈ τ.support, (∀ j, S.Z.HasVec (d.1 j)) ∧ ∀ i, S.Z.HasVec (d.2 i)
   316|   indep : ∀ β τ τ', S.IsExpansion t Φ β τ → S.IsExpansion t Φ β τ' → ∀ c : S.Classes t Φ β, S.pairAt τ c = S.pairAt τ' c
   318|   cls : ∀ β, Finite (S.Classes t Φ β)
   320|   gam : ∀ β (c : S.Classes t Φ β), S.invGam c ≠ 0
   322|   wts : ∀ i, i < D.R.m → WtOK G (.top t i) ∧ WtOK G (.chi i D.R.m)
   324|   br : ∀ τ, Formalism.L2.Col.Br.Interlace G.sp.topDec.rank.symm (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ) ∧
   325|     Formalism.L2.Col.Br.SameShift (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ)
   327|   read : ReadOK (listedWt G (.grid 0 D.R.m)) ∧ ReadOK (listedWt G (.grid D.R.m D.R.m))

[def] GlobalTheory.RowClaim.{ProjAt, FlipAt, UnfoldAt, JetsAt}  (StepUnfold.lean:96-120)
    96| def ProjAt : Prop := ∀ t (x : A.fam.amb.FR t), x ∈ (A.fam.R t).goodF A.fam.X →
    97|   R.e0 (ch.cv.lift t (R.jX t x)) = ch.cv.lift t (R.jX t x)
    99| def FlipAt : Prop :=
   100|   ∃ (τi : PolRow ch.G × PolDown ch.G →₀ ℂ) (z : T → ℂˣ), ∀ t, z t ∈ xiVals R.toLevCh t ∧ ∀ Φ,
   101|     ∃ τ, IsFlipFin t ch.S.B ch.rm Φ τ ∧ ∀ M : Vol ch.G, M.Is t → ∀ y,
   102|       TotConv ch.W M (oppPath t D.R.m) (oppTens ch.W t τi τ) (formTop ch t y) ∧
   103|       thetaChi ch.W ch.M ch.ρ Φ (ch.cv.lift t y) =
   104|         ((z t : ℂ) * cTot ch t)⁻¹ • liftT ch.W M (oppPath t D.R.m) (oppTens ch.W t τi τ) (formTop ch t y)
   106| def UnfoldAt : Prop := ...
   115| def JetsAt : Prop := ...
```

## COMPILE VERIFICATION

- Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_a.tex" --name P6_S6_a_stCref`
- Result: **OK**, **61 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `Missing character:` lines** in `paper/tex/build/P6_S6_a_stCref/main.log`, 0 overfull boxes in edited or added lines (all 8 overfull boxes > 10pt are in pre-existing lines 62--273), pure 7-bit ASCII, LF line endings preserved.

## CHANGED OR ADDED RESULTS

res:P6.S6.R08.D5
rem:P6.S6.R08.ledger
res:P6.S6.R08.L1
res:P6.S6.R10a
rem:P6.S6.R10a.ledger
