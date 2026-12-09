# Pass 3 Referee Report: `P7_S6_c`

Blind Lean unfolding notes written prior to reading `P7_S6_c.tex`, `P7_S6_c.closure.md`, or `CLOSURE (PASS 3)` of `P7_S6_c.evidence.md`: `paper/tex/build/scratch_ref3_P7_S6_c/blind_lean_notes.md`.

Mechanical integrity (`diff_changed_labels.py P7_S6_c`): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines; rebuilt via `build_section.py ... --name P7_S6_c_g`: OK, 37 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 non-ASCII characters, pure LF.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P7.S6.R15.L10` | `Formalism.L2.GlobalTheoryTheory.Br.forms_extend_holds` | DEVIATION | Statement is true, matching `FormsCarriedToComplement`, but its inline definition of the lower-map tie (`LowerMapTieS`) omitted the definitions of $b_Z(u,z_0)$ and $m_Z(u,z_0)$, evaluation at $1$ on the RHS, the shifted determinant-shift weights $\lambda_m^{\mathrm{tr}}, \mathrm{sg}^{\mathrm{tr}}$, and the invertibility condition on $b_Z(u,z_0)$ (automatic via `bZ_isUnitS`). | Explicitly defined $b_Z(u,z_0)$ and $m_Z(u,z_0)$, the shifts $\lambda_m^{\mathrm{tr}},\mathrm{sg}^{\mathrm{tr}}$, evaluation at $1$ on the RHS, and the invertibility hypothesis in `L10`. |
| `res:P7.S6.R15.L13` | `GlobalTheory.Mem.Col2.PerConj.period_conj` | EXACT | Matches all 5 clauses of `period_conj` (injectivity, range $\subseteq \mathrm{pt}_C$, surjectivity onto $\mathrm{pt}_C$, period identity $\mathrm{per}(w,F)=\mathrm{ipP}(j_M F, w)$, strict positivity $\re\mathrm{ipP}(z,z)>0$ on $\mathrm{pt}_C\smallsetminus\{0\}$), scoped to column data $\mathsf w$ as in `L3` and `R15`. | None needed. |
| `res:P7.S6.R15.L14` | `GlobalTheory.PerQ.lowerTieTwAt_all` | EXACT | Matches all 3 clauses of `LowerTieTwAt` (`PtT` into `ptC`, `SgInterlace`, `PendTw` with `br = brOne` and (C1)–(C3) with (C3) as an equivalence), plus the correctly proved equal determinant shift $\mathrm{sg}(\tau)_{N_m-1}=\lambda_m(\tau)_{N_m}$ (`members_sameShift`). | None needed (statement exact; proof Step 4 repaired below). |
| `res:P7.S6.R15.L15` | `GlobalTheory.Mem.FormSym.formsTiedSym_std` | WRONG | Clause (c) falsely claimed the step-$m$ level character $\chi_m$ has local factor $\psi_{0,v}(\theta_0(\bar\gamma_v))\prod_{s=0}^{m-1}\chi_{B,v,s}(\det\mathrm{blk}_s(\bar\gamma_v))$ with $\mathrm{blk}_s$ of size $t+1$. In Lean (`lamSym`, `lamJ`, `blkMat`, `rSym`), each block has size **$t\times t$** starting at $r=k+m-1$ (so $N_m=r+mt+1$), and the additive argument is $\theta_m(M)=\sum_{1\le j\le r-1,\,j\ne k}M_{j,j+1}$, NOT $\theta_0(M)=\sum_{j=1}^{k-1}M_{j,j+1}$. Also in (S2), `IdG.chi` matches `I.Ch.chi` on units ($0\le s<m$). (Note: `Ch(u,0)` singleton is true from the proof of `formsTiedSym_std`, though the theorem signature asserts `Unique` only at `B.R.m`.) | Corrected clause (c) to $\theta_m$ and $t\times t$ blocks on indices $r+st+1,\dots,r+(s+1)t$; tightened (S2) to units represented by natural numbers for $0\le s<m$. |
| `res:P7.S6.R15.L16` | `GlobalTheory.Mem.Col2.LowerTie.lowerMap_tie` | WRONG | Statement used undefined objects $b_Z(u,z_0)$ and $m_Z(u,z_0)$ before they were defined anywhere in the paper (first defined inside `L16`'s proof). Also `lowerMap_tie` requires only `I.StdF` (not `I.StdLvC`, bundled in `L15`~(b)). | Cross-referenced $b_Z(u,z_0)$, $m_Z(u,z_0)$, and shifted frame evaluations now defined in `L10`, and noted that only the word-level standardness clauses (`StdF`) are needed. |
| `res:P7.S6.R15.L17` | `GlobalTheory.Mem.Col2.TC.colsTiedSym_std` | WRONG | Explicitly asserted "have the level-character shapes of \cref{res:P7.S6.R15.L15}~(c)", directly inheriting the false $(t+1)\times(t+1)$ block size and $\theta_0$ superdiagonal sum at step $m$ from `L15`~(c). | Automatically corrected once `L15`~(c) was repaired (no edit needed to `L17`'s statement text). |
| `res:P7.S6.R15` | `GlobalTheory.T.period_entries_tie_and_level_valuations_at_built` | EXACT | Statement unchanged in Pass 3; matches all 6 `Lg1` conjuncts of `period_entries_tie_and_level_valuations_at_built` / `six_rows_at_member_alt` (with pointwise and polymorphic-bundle unpacking documented in `rem:P7.S6.R15.cmp`~(1)). | None needed. |

### Verbatim Lean evidence for DEVIATION and WRONG verdicts

**`res:P7.S6.R15.L10` & `res:P7.S6.R15.L16` (`FormsCarriedToComplement`, `LowerMapTieS`, `bZ`, `mZ`, `lowerMap_tie`):**

```lean
[def] Formalism.L2.GlobalTheoryTheory.Br.FormsCarriedToComplement  (Formalism/LocalToGlobal/GlobalTheory/BlockActions/ClassMapEstimateOfPartial.lean:21-24, dom=1)
    21| def FormsCarriedToComplement : Prop :=
    22|   ∀ (D : D7) (u : D.what₂.Word) (Ch : ℕ → Type) (chOf : ∀ i, (D.mem u).C.cls i → Ch i) (Tf : FormsTiedSym D u Ch chOf),
    23|     Formalism.L2.Rows.LowerMapTieS Tf → ∀ φ ∈ (D.fm u).Fi D.R.m, Pt D u φ ∈ (D.fm u).ptC

[def] Formalism.L2.Rows.LowerMapTieS  (Formalism/LocalToGlobal/HilbertRowConditions/RowPin.lean:16-26, dom=1)
    16| def LowerMapTieS {D : D7} {u : D.what₂.Word} {Ch : ℕ → Type} {chOf : ∀ i, (D.mem u).C.cls i → Ch i}
    17|     (Tf : Formalism.L2.Forms.FormsTiedSym D u Ch chOf) : Prop :=
    18|   IsUnit (Formalism.L2.Forms.bZ u Tf.til.z0).det → ∀ (ψ : (D.mem u).P.Wz) (c : (D.fm u).clsP)
    19|     (P : MvPolynomial (D.what₂.Tau × Fin (D.R.N D.R.m) × Fin (D.R.N D.R.m)) ℂ),
    20|     P ∈ Formalism.L2.Forms.CSpan ((D.fm u).lam D.R.m) →
    21|     (∀ s, Tf.eWz ψ c s =
    22|       Formalism.L2.Forms.fnOf _ (Formalism.L2.Forms.shiftOf (Formalism.L2.Forms.lamT u D.R.m)) (Formalism.L2.Forms.mZ u Tf.til.z0) P
    23|         ((Tf.val D.R.m le_rfl (Or.inr rfl)).eY s)) →
    24|     Tf.valP.eW ((D.mem u).P.lowerMap ψ) c =
    25|       Formalism.L2.Forms.fnOf _ (Formalism.L2.Forms.shiftOf (Formalism.L2.Forms.sgT u)) 1 (Formalism.L2.Ker.brTen D u P)

[def] Formalism.L2.Forms.bZ  (Formalism/LocalToGlobal/HermitianForms/TiedBr.lean:24-27, dom=1)
    24| def bZ (u : D.what₂.Word) (z0 : Fin (D.R.N D.R.m) → D.host.E) :
    25|     Matrix (Fin (D.R.N D.R.m)) (Fin (D.R.N D.R.m)) D.host.E :=
    26|   fun a b => if hb : (b : ℕ) < D.R.N D.R.m - 1 then iXm D a ⟨b, hb⟩ else z0 a / ((D.mem u).A.T : D.host.E)

[def] Formalism.L2.Forms.mZ  (Formalism/LocalToGlobal/HermitianForms/TiedBr.lean:28-31, dom=1)
    28| def mZ (u : D.what₂.Word) (z0 : Fin (D.R.N D.R.m) → D.host.E) :
    29|     D.what₂.Tau → Matrix (Fin (D.R.N D.R.m)) (Fin (D.R.N D.R.m)) ℂ :=
    30|   atInf (embT D) (bZ u z0)⁻¹

[theorem] GlobalTheory.Mem.Col2.LowerTie.lowerMap_tie  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/LowerMapTie.lean:14-17, dom=2)
    14| theorem lowerMap_tie : ∀ {B : Base} {X : PreX B.toPre} (I : TC B X), I.Ok → TC.Pins B X → ∀ (l : I.Laws) (Z : TC.Later B (I.cols l)), ∀ (u : B.Word) (Ch : ℕ → Type) (chOf : ∀ i, ((I.rec7 l Z).mem u).C.cls i → Ch i) (F : FormsTiedSym (I.rec7 l Z) u Ch chOf), I.StdF l Z u F → Formalism.L2.Rows.LowerMapTieS F
```

**`res:P7.S6.R15.L15` & `res:P7.S6.R15.L17` (`lamM_eq`, `lamSym`, `lamJ`, `blkMat`, `rSym`, `rSD`, `IdG`):**

```lean
Formalism/LocalToGlobal/HermitianForms/TiedSym.lean:12-18, 58-60
    12| def rSD (R : Ranks) : ℕ := R.m / 2 - 1
    14| theorem rSym_rSD (R : Ranks) : rSym R.k (rSD R) = R.r := by
    58|   lamM_eq : ∀ a v h (M : HSym D (D.R.N D.R.m) true v), ((lamM a v h M : ℂˣ) : ℂ) =
    59|     lamSym (gl.psi0 a v h) (gl.chiB a v h) D.R.k (rSD D.R) D.R.t D.R.m
    60|       ((M : GL (Fin (D.R.N D.R.m)) (kv D.host.F v)) : Matrix (Fin (D.R.N D.R.m)) (Fin (D.R.N D.R.m)) (kv D.host.F v))

[def] Formalism.L2.Forms.lamSym  (Formalism/LocalToGlobal/HermitianForms/DefsSym.lean:153-155, dom=1)
   153| def lamSym (ψ : AddChar κ ℂ) (χ : ℕ → MulChar κ ℂ) (k rS t nb : ℕ) (M : Matrix (Fin n) (Fin n) κ) : ℂ :=
   154|   lamJ ψ χ (rSym k rS) t nb k M

Formalism/LocalToGlobal/HermitianForms/DefsSym.lean:11
    11| def rSym (k rS : ℕ) : ℕ := k + 2 * rS + 1

Formalism/LocalToGlobal/HermitianForms/PsiZeroNontrivialCharacter.lean:24-29
    24| def blkMat (a t i : ℕ) (M : Matrix (Fin n) (Fin n) k) : Matrix (Fin t) (Fin t) k :=
    25|   fun s s' => entN M (a + i * t + s) (a + i * t + s')
    27| def lamJ (ψ : AddChar k ℂ) (χ : ℕ → MulChar k ℂ) (a t nb skip : ℕ) (M : Matrix (Fin n) (Fin n) k) : ℂ :=
    28|   ψ (∑ x : Fin n, ∑ y : Fin n, if (x : ℕ) + 1 = y ∧ (y : ℕ) < a ∧ (y : ℕ) ≠ skip then M x y else 0) *
    29|     ∏ i ∈ Finset.range nb, χ i (blkMat a t i M).det

Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/LatAtLattice.lean:330-336
   330| structure IdG (G : GLoc (I.rec7 l Z).host.F (I.rec7 l Z).host.E (sigD (I.rec7 l Z)) (I.rec7 l Z).host.g) : Prop where
   331|   piG : G.piG = X.piG
   332|   psi : ∀ j v h (w : {w // w ∈ (B.primes X).vGs}), w.1.under (𝓞 B.host.F) = v → ∀ n : ℕ,
   333|     G.psi0 j v h (n : kv B.host.F v) = B.embLL (I.Ch.psi0 w (n : 𝓞 B.fields.E ⧸ w.1.asIdeal))
   334|   chi : ∀ j v h (w : {w // w ∈ (B.primes X).vGs}), w.1.under (𝓞 B.host.F) = v → ∀ (s : Fin B.R.m) (n : ℕ)
   335|     (c : (𝓞 B.fields.E ⧸ w.1.asIdeal)ˣ), (c : 𝓞 B.fields.E ⧸ w.1.asIdeal) = n →
   336|     G.chiB j v h s.1 (n : kv B.host.F v) = B.embLL ((I.Ch.chi s w c : B.LLˣ) : B.LL)
```

---

## PROOF REVIEW

All 74 Pass 3 `\LeanRef` pointers were verified via `rhq.py sig` (all 74 exist), and all `\cref`/`\eqref` targets resolve in `P7_S6_c.tex` or `label_index.tsv`. Findings:

### 1. `res:P7.S6.R15.L15` — **blocker** (wrong character formula + disguised outline over 174 declarations)
- **Issue**:
  1. Step 4 (line 397) repeated the false step-$m$ / $\Xlast$ local character formula $\psi_{0,v}(\theta_0(\bar\gamma_v))\prod_{s=0}^{m-1}\chi_{B,v,s}(\det\mathrm{blk}_s(\bar\gamma_v))$ (missing $\theta_m$ and $t\times t$ block size; see verbatim `lamSym`/`lamJ`/`blkMat` above).
  2. The 25-line proof is a **disguised outline** sketching over `GlobalTheory.Mem.FormSym.formsTiedSym_std` (`dom=174`) across unopened internal `ColIn` / `TC` records (`DecoF`, `cosetIn`, `PtOf`, `kStd`, `yStd`, `lvG`, `lvQ`) by wrapping large multi-step sub-engines in single-sentence `(formalized as \LeanRef{...})` citations:
```lean
GlobalTheory.DnMove.dnNatTieG_cols => [theorem] GlobalTheory.DnMove.dnNatTieG_cols  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ChartTiedLevelChainHost.lean:48-59, dom=50)
GlobalTheory.Mem.Col2.TC.levels_top_row_sym => [theorem] GlobalTheory.Mem.Col2.TC.levels_top_row_sym  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/LevelsTopRowSym.lean:217-225, dom=36)
GlobalTheory.Mem.Col2.UpChart.upNatTie => [theorem] GlobalTheory.Mem.Col2.UpChart.upNatTie  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/InvSmulMem.lean:281-330, dom=32)
GlobalTheory.Mem.Col2.OneLevel.stepBefore_oneLevel => [theorem] GlobalTheory.Mem.Col2.OneLevel.stepBefore_oneLevel  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ChartTiedTopLevelChain.lean:369-485, dom=27)
GlobalTheory.Mem.Col2.TC.GLev0.glev_zero => [theorem] GlobalTheory.Mem.Col2.TC.GLev0.glev_zero  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/LevelTwistPrimesStepZeroCharacterEqOne.lean:571-574, dom=22)
GlobalTheory.Mem.Col2.Reside.swapLaws => [theorem] GlobalTheory.Mem.Col2.Reside.swapLaws  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/InclMulInvMul.lean:383-398, dom=21)
GlobalTheory.Mem.Col2.TC.til_ties => [theorem] GlobalTheory.Mem.Col2.TC.til_ties  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/HermitianFormLastCoordinateUniformizerVectorSelf.lean:1086-1144, dom=5)
```
- **Fix applied**: Repaired the step-$m$ / $\Xlast$ local character formula in `L15`~(c) and Step 4; honestly labeled `L15`'s proof as a structural assembly outline whose multi-step sub-engines remain open in the restored `\begin{remark}[Ledger]\label{res:P7.S6.R15.Ledger}` item~(1).

### 2. `res:P7.S6.R15.L17` and `res:P7.S6.R15.Ledger` — **blocker** (inherited wrong formula + disguised outline over 243 additional declarations / premature Ledger removal)
- **Issue**: `L17` (`GlobalTheory.Mem.Col2.TC.colsTiedSym_std`, `dom=417`, 243 declarations beyond `L15`) inherited `L15`~(c)'s false character formula and compressed 243 additional declarations of Hermitian-side transport into a 15-line proof using `\LeanRef`s of size up to `dom=136`, while Pass 3 prematurely converted `res:P7.S6.R15.Ledger` from `[Ledger]` to `[Note]` claiming 0 open items:
```lean
GlobalTheory.Mem.Col2.TC.hermitian_data_at_level_prime => [theorem] GlobalTheory.Mem.Col2.TC.hermitian_data_at_level_prime  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/HermitianDataAtLevelPrime.lean:18-63, dom=136)
GlobalTheory.Mem.Col2.TC.herm_rest_tied => [theorem] GlobalTheory.Mem.Col2.TC.herm_rest_tied  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/HermitianColumnsGeneratorsBaseLatticesFunctional.lean:16-34, dom=63)
GlobalTheory.Mem.Col2.TC.intV_coe_eq_inclE_of_T_mem => [theorem] GlobalTheory.Mem.Col2.TC.intV_coe_eq_inclE_of_T_mem  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/StepZeroLevelTypePrimeOrientationFramesFunctiona.lean:255-303, dom=34)
GlobalTheory.Mem.Col2.TC.stepZeroLevel_functional_residueField => [theorem] GlobalTheory.Mem.Col2.TC.stepZeroLevel_functional_residueField  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/StepZeroLevelTypePrimeOrientationFramesFunctiona.lean:187-252, dom=31)
GlobalTheory.Mem.Col2.TC.hermColsCh_of_forms => [theorem] GlobalTheory.Mem.Col2.TC.hermColsCh_of_forms  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/HermitianColumnChoicesOfFormsLevelsClasses.lean:68-83, dom=29)
```
- **Fix applied**: Honestly labeled `L17`'s proof as an outline modulo `\cref{res:P7.S6.R15.Ledger}~(2)` and restored `\begin{remark}[Ledger]\label{res:P7.S6.R15.Ledger}` recording the two open sub-engine items (`L15` dom 174, `L17` dom 417 / 243 beyond `L15`) while recording that `L13`, `L14`, `L16` (former items (2) for (iv), (3), and (1)(c)) are genuinely closed.

### 3. `res:P7.S6.R15.L16` statement — **blocker** (undefined objects in statement)
- **Issue**: Statement used $b_Z(u,z_0)$ and $m_Z(u,z_0)$ before they were defined anywhere in the paper (only defined in `L16`'s proof).
- **Fix applied**: Defined $b_Z(u,z_0)$ and $m_Z(u,z_0)$ in `L10` and cross-referenced them in `L16`.

### 4. `res:P7.S6.R15.L14` Step 4 proof — **major** (inverted transpose-inverse exponents)
- **Issue**: Step 4 wrote $\kappa^P_{w,c}(z)=(Q^P_{w,c})^{-\mathsf T}\cdot_{\mathrm{sg}^{\mathrm{tr}}}\mathrm{pol}(z_c)$, $\kappa^M_{w,c}(f)=(Q^M_{w,c})^{-\mathsf T}\cdot_{\lambda^{\mathrm{tr}}}\mathrm{pol}(\mathrm{tr}_{\mathrm{tilPt}(c)}(f))$, $\sigma_0(Q^{-\mathsf T}\cdot_\nu F)\in\mathrm{IntSpan}_w(\nu)$, and $v_c=(Q^P_{w,c})^{\mathsf T}\cdot_{\mathrm{sg}^{\mathrm{tr}}} G_c$, and confused $(g',g)$ with $(g'^{-1},g^{-1})$ in \eqref{eq:P7S6R15-br-pullback}. In Lean, `invTrK(g) = (g⁻¹)ᵀ`, so `invTrK(bP⁻¹) = bPᵀ` (and in `ExistsIntegralHyperplaneFormOfLocalCoordsIntegra.lean:47`, `rhoVr bP G = bP^{-T} • G`), matching `L6` where $B'=Q^{-\mathsf T}$ is a $w$-basis of $\mathcal L^\vee$ and $(B'^{-1})=Q^{\mathsf T}$:
```lean
[def] GlobalTheory.PerQ.Co.coP  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/CoP.lean:28-35, dom=1)
    32|     actP (I.perIn u a).sgT (invTrK (Formalism.L2.DIV.embGL (Formalism.L2.Col.embAt B.embLL B.fields.emb) (bP I u a w c)⁻¹)) ∘ₗ

Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RhoVrBrAtEqBrStd.lean:63-67, 73-75
    63|   have e1 : ∀ {m : ℕ} (g : GL (Fin m) E) (τ : ι) (a b : Fin m),
    64|       ((invTrK (embGL emb g) τ : GL (Fin m) K) : Matrix (Fin m) (Fin m) K) a b =
    65|         emb τ (((g⁻¹ : GL (Fin m) E) : Matrix (Fin m) (Fin m) E) b a) := fun g τ a b => rfl
    66|   have key := BranchFormula.brAt_eq_pullback hN hI hS (invTrK (embGL emb B')) (invTrK (embGL emb B))
    73|   show rhoK sg (invTrK (embGL emb B'⁻¹)) _ = Br.brStd hN lam sg (rhoK lam (invTrK (embGL emb B⁻¹)) G)
```
- **Fix applied**: Corrected all four exponents in Step 4 of `L14` (`(Q^P_{w,c})^{\mathsf T}`, `(Q^M_{w,c})^{\mathsf T}`, `Q^{\mathsf T}`, `(Q^P_{w,c})^{-\mathsf T}`) and clarified $(g',g)=((Q^M_{w,c})^{-\mathsf T},(Q^P_{w,c})^{-\mathsf T})$ vs its inverse pair $((Q^M_{w,c})^{\mathsf T},(Q^P_{w,c})^{\mathsf T})$. The rest of `L14` (`lowerTieTwAt_all`, `dom=69`) is genuinely proved on the page.

### 5. `res:P7.S6.R15.L16` proof — **major** (spurious dependency on unused $\mu_0$-law $l_0$)
- **Issue**: Line 413 cited `\cref{res:P7.S6.R15.L14}~(b)` for interlacing, silently introducing the $\mu_0$-law $l_0$ that `L15`/`L16` explicitly disclaim. Lean obtains interlacing directly from `F.valP` via `Formalism.L2.Forms.sg_interlace`:
```lean
Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/LastAllTranspose.lean:182-186
   182|   have hI : ∀ τ i, 0 ≤ Br.bBr (N_m_succ B.R) (B.wts.lamTrue u B.R.m τ) (B.wts.sgTrue τ) i := by
   183|     intro τ i
   184|     have h := (Formalism.MainNotions.product_first_zeroth_parts.interlaceTr (I.rec7 l Z) u (sg_interlace F.valP) τ i).1

[theorem] Formalism.L2.Forms.sg_interlace  (Formalism/LocalToGlobal/HermitianForms/Interlace.lean:133-166, dom=13)
   133| theorem sg_interlace {D : D7} {u : D.what₂.Word} {K : ClsPTied u} (W : ValPTied u K) :
   134|     (D.fm u).SgInterlace
```
- **Fix applied**: Replaced the citation of `L14`~(b) in `L16`'s proof with the direct Harish-Chandra / `sg_interlace` argument (as in Step 1 of `L14`, without using $l_0$). `L16` is genuinely proved on the page.

### 6. `res:P7.S6.R15.L10` statement and proof — **major** (underspecified `LowerMapTieS` and wrong diagonal matrix in proof)
- **Issue**: Statement underspecified `LowerMapTieS`, and line 251 of the proof wrote `$\mathrm{diag}(1,\dots,1,a)$-equivariance` where Lean `stab_of_ext` uses `embGL γ = diag(γ, 1)`-equivariance:
```lean
Formalism/LocalToGlobal/GlobalTheory/BlockActions/FormsOfLatticeExtension.lean:408-413
   408|   have hK : (fun τ => atInf (Formalism.L2.Forms.embT D) (dgE (γ : Matrix _ _ D.host.E)) τ) = fun τ =>
   409|       ((Formalism.MainNotions.PrimeDegreeVariant.embGL ℂ _ _ (Nm_succ D.R) (glT (γ : Matrix _ _ D.host.E) hγu τ) : GL (Fin (D.R.N D.R.m)) ℂ) :
   410|         Matrix (Fin (D.R.N D.R.m)) (Fin (D.R.N D.R.m)) ℂ).transpose :=
   411|     funext fun τ => (embGL_glT _ hγu τ).symm
   412|   have hB := congrArg (Formalism.L2.Ker.brTen D u) hPe
   413|   rw [map_smul, map_smul, hK, brTen_blkRowS Tf] at hB
```
- **Fix applied**: Made `L10`'s statement of `LowerMapTieS` explicit ($b_Z, m_Z$, shifts, evaluation at $1$, invertibility) and fixed `\mathrm{diag}(1,\dots,1,a)` to `\operatorname{diag}(\gamma,1)` in `L10`'s proof.

### 7. `res:P7.S6.R15.L15`~(S2) & `res:P7.S6.R15`~(i) proof — **minor** (unit restriction and $\theta_0$ symbol clash)
- **Issue**: `IdG.chi` matches `I.Ch.chi` on units ($0\le s<m$), and `R15`~(i) proof used $\theta_0$ as the additive argument for step $m$ (clashing with $\theta_0$ at step $0$).
- **Fix applied**: Tightened `L15`~(S2) and changed $\theta_0 \to \theta_m$ in `R15`~(i) proof.

### 8. `res:P7.S6.R15.L16` hypothesis — **minor** (`StdF` vs `StdLvC`)
- **Issue**: `L16` stated all of `L15`~(b) (which includes `StdLvC`) whereas `lowerMap_tie` requires only `I.StdF`.
- **Fix applied**: Added parenthetical note in `L16`'s statement that only the word-level standardness clauses (`StdF`, without intermediate chart projections or ambient step-$(m-1)$ frame) are needed.

### Verified genuinely closed in Pass 3
- `res:P7.S6.R15.L13` (`GlobalTheory.Mem.Col2.PerConj.period_conj`, `dom=7`, full `CevInjective.lean` PROOF-READ) and the direct closure of `res:P7.S6.R15`~(iii),(iv) without `colsTwPTiedS_std` (`TupleLayerCompatibilitiesOfXPrime.lean:33,45` PROOF-READ confirming `ptE.per` is literally `period_conj`).
- `res:P7.S6.R15.L14` (`GlobalTheory.PerQ.lowerTieTwAt_all`, `dom=69`, after fixing Step 4 exponents) and `res:P7.S6.R15`~(ii).
- `res:P7.S6.R15.L16` (`GlobalTheory.Mem.Col2.LowerTie.lowerMap_tie` / `lowerMap_std`, `dom=2`, 46 lines, after defining $b_Z, m_Z$ in `L10` and fixing the `sg_interlace` dependency).

---

## LEDGER REMARKS

1. `\begin{remark}[Ledger]\label{res:P7.S6.R15.Ledger}` (restored from `[Note]`): remains open with two items — the real intermediate chains behind the structural outlines of `res:P7.S6.R15.L15` (`GlobalTheory.Mem.FormSym.formsTiedSym_std`, dom 174) and `res:P7.S6.R15.L17` (`GlobalTheory.Mem.Col2.TC.colsTiedSym_std`, dom 417 = 243 declarations beyond `L15`), built from the unopened internal `ColIn`/`TC` records of `res:P14.S2.R31b`. Former Ledger items (1)(c) (`lowerMap_tie`), (2) (twisted period ties as used in `R15`~(iv)), and (3) (`lowerTieTwAt_all`) are genuinely closed by `L16`, `L13`, and `L14`.

---

## CHANGED OR ADDED RESULTS

- `res:P7.S6.R15.L10`
- `res:P7.S6.R15.L13`
- `res:P7.S6.R15.L14`
- `res:P7.S6.R15.L15`
- `res:P7.S6.R15.L16`
- `res:P7.S6.R15.L17`

---

## CHANGED BY THE REFEREE

- `res:P7.S6.R15.L10`
- `res:P7.S6.R15.L15`
- `res:P7.S6.R15.L16`

---

## REQUESTS TO OTHER FILES

- `label_index.tsv`: add `res:P7.S6.R15.L13`, `res:P7.S6.R15.L14`, `res:P7.S6.R15.L15`, `res:P7.S6.R15.L16`, `res:P7.S6.R15.L17` (keep `res:P7.S6.R15.Ledger` with title `Ledger`).
- `P16_S15.tex`: retain `res:P7.S6.R15.Ledger` in the Appendix D ledger table, updating its remaining count to 417 declarations (`colsTiedSym_std`, subsuming `formsTiedSym_std` dom 174; `lowerTieTwAt_all` dom 69, `period_conj` dom 7, `lowerMap_tie` dom 2 are closed, and `colsTwPTiedS_std` dom 281 is not needed in `P7_S6_c`).
- `P14_S2_i.tex` (lines 370, 384): references to `res:P7.S6.R15.Ledger`~(1)(c) (`LowerMapTieS`) can now cite `res:P7.S6.R15.L16` and `res:P7.S6.R15.L10`.
- `P14_S2_c.tex`, `P14_S2_h.tex`, `P14_S4_f.tex`: retain references to `res:P7.S6.R15.Ledger` for `colsTiedSym_std` (now stated in `res:P7.S6.R15.L17` with open sub-engines in `res:P7.S6.R15.Ledger`~(1)--(2)); in `P14_S2_c.tex`, `colsTwPTiedS_std` (dom 281) remains open there if required by `P14.S2.R26.L2`.
- Carried forward: `P7_S6_b.tex` (`res:P7.S6.R12.Ledger`~(5) can cite `res:P7.S6.R15.L8`).
