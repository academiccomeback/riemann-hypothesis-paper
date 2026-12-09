# Pass 3 Referee Report: `P7_S7_e`

Blind unfolding completed prior to reading `P7_S7_e.tex`, `P7_S7_e.closure.md`, or `P7_S7_e.evidence.md` (notes saved at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P7_S7_e/blind_lean_notes.md`). Build after repairs (`--name P7_S7_e_g`): OK, 68 pp., 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 non-ASCII characters, 62 expected cross-section references (all present in `label_index.tsv`), 0 open `Ledger` remarks.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P7.S7.R40.L33` | `Formalism.MainNotions.ColumnSystems.Pf.extendedClosedForm` | `EXACT` | None; matches `ExtendedClosedForm` (`admitted D -> Closed (ExtendedAllConclusions D)`) as unfolded in `D1`/`D2`. | None. |
| `res:P7.S7.R40.L34` | `Formalism.MainNotions.ColumnSystems.Pf.closed_extendedAllConclusions` | `WRONG` | Part (a) claimed `(C2)` with $C_s := C_\kappa(C_m + 4C_{E1} + C_{E2} + 15)$ without requiring $C_m \ge 0$ and $C_\kappa > 0$ (required by `kap_core`/`rest2`; concrete counterexample at $c = 0, C_\kappa = 1, C_m = -100, C_{E1} = C_{E2} = 1$, where $\kappa_P(1) > 0 > -80 = C_s$). Also conflated per-$X$ bounds with universal predicates `(C3)` and `(C10)`. | Added $C_m \ge 0$ and $C_\kappa > 0$ for `(C2)` in part (a) and separated the per-$X$ standard bounds from the universal conclusions `(C3)`, `(C10)`, `(C5)`, `(C2)`, `(C7)`. |
| `res:P7.S7.R40.L36` | `Formalism.MainNotions.ColumnSystems.Pf.lemma44_identity_of_raw_tail` | `DEVIATION` | First root `lemma44_identity_of_raw_tail` is pointwise in the constants and assumes `KeptBLAt`, whereas (a) stated only the $\mathcal T$-wrapped form discharging `KeptBLAt` via `restKeptBL`; preamble wrote `InGen` as generators of $\mathbf L_j$ rather than $\mathrm{SSZ}_j$, and `FormAt` omitted explicit `(C_m)` in $m_0(C_m)$ and explicit "kept $\beta,\beta'$". | Added the fixed-constants statement matching `lemma44_identity_of_raw_tail` to (a) alongside the $\mathcal T$-corollary, tightened `InGen` to $\mathrm{SSZ}_j(m,\beta_j)$, and tightened `FormAt` to explicitly specify kept $\beta,\beta'$ and $\mathbf L_j(m_0(C_m))$. |
| `res:P7.S7.R40.L39` | `Formalism.MainNotions.ColumnSystems.Pf.blockRankAt` | `EXACT` | None; (a) matches `blockRankAt` (with the stronger isomorphism `L_tot` proved via `ltot_inj`), (b) matches `satAt`, (c) matches `smithAt_all` and `partners_to_factors_holds`. | None. |
| `res:P7.S7.R40.L40` | `Formalism.MainNotions.ColumnSystems.Pf.upper_count_of_top_rows` | `WRONG` | Preamble defined $N_i := -\lambda_{r-s+i}$ for $r-s+i < r$ (and $0$ otherwise) for general $s \in \N, r \ge 1$; when $s > r$, $r-s+i < 0 < r$ triggers an ill-defined negative coordinate index in $\Z^r$, whereas Lean `pairN` uses truncated natural subtraction `(r \dot- s) + i < r`. Also wrote `(with C_0 >= 880)` instead of `(with threshold T_0 >= 880)` in (b) and bundled `RestCountUp`, `RestTail`, `RestCountLow` beyond the first root. | Replaced $r-s+i$ by $(r\dot- s)+i$ in the definition of $N_i$ and clarified `(with threshold T_0 >= 880)` in (b). |
| `res:P7.S7.R40.L41` | `Formalism.MainNotions.ColumnSystems.Pf.restBlockForm_of` | `WRONG` | Part (b) used undefined predicates "valid ties" (`TieOK`) and "odd-place variable" (`OddV`) on an abstract block datum $D$, omitting essential hypotheses (notably disjointness of tie positions and covector sign $\epsilon_{\mathrm{pos}_i+1} = -$, without which (b) is false). Also wrote `(with C_m >= 17)` instead of `(with threshold T_1 >= 17)` in (c) (and discharged the conditional first root unconditionally via `lemma_five_two_first_holds` and `restKapNum_of`). | Explicitly stated all five tie-validity conditions (`TieOK`) and the definition of non-end variables (`OddV`) in (b), clarified specialization to segment block data, and clarified `(with threshold T_1 >= 17)` in (c). |
| `res:P7.S7.R40.L42` | `Formalism.MainNotions.ColumnSystems.Pf.restForm` | `DEVIATION` | Part (b) (`testFlatAt1`) left $\Top_{\mathrm{loc}}, a_{\mathsf T}, b_{\mathsf T}$ unbound, omitted the assertion that $e^\sharp$ is of type $1$, wrote $e^\vee$ instead of the file's notation $e^\sharp$, and abbreviated the `IsFlatTheta` compatibility matching $e, e^\sharp$ at $g=I$. | Quantified $\Top_{\mathrm{loc}}, a_{\mathsf T}, b_{\mathsf T}$ explicitly, asserted that $e^\sharp$ is of type $1$, stated the `IsFlatTheta` compatibility with $g_e, g'_{e^\sharp}$ at $g=I$, and harmonized $e^\vee \to e^\sharp$. |
| `res:P7.S7.R40.L43` | `Formalism.MainNotions.LemmaBAlt.lifted_column_order` | `EXACT` | None; (a) matches `column_kernel_components_integral` and `lifted_column_order` (with `frobCong` for $f \ge 1$), and (b) matches `lifted_column_congruence` (`SgVanish`, `SgW`). | None. |
| `res:P7.S7.R40.L44` | `Formalism.MainNotions.ColumnSystems.Pf.restCols` | `EXACT` | None; matches `RestCols` / `ColsAt` and all 15 fields of `ColSys`. | None. |
| `res:P7.S7.R40.L45` | `Formalism.MainNotions.ColumnSystems.Pf.restPre` | `WRONG` | Part (i) had a wrong index for the tie-level factors: wrote $f_{H,j,i} := h_{\mathrm{top}}(\pi_{j,i})^{P_{j,i}}$ of order $o_{H,j,i} := P_{j,i}$ instead of $\pi_{j,\sigma_j+i}$ and $P_{j,\sigma_j+i}$ for $i < t_j := s_j \dot- \sigma_j$ (`l2x`/`l2P`/`uTop`), and used the symbol $h_{\mathrm{top}}$ in the statement before defining it in the proof. Also wrote `(with C_{E1}, C_{E2} >= 17)` instead of `(with threshold T_1 >= 17)`. | Defined $h_{\mathrm{top}}(x)$ in the statement, corrected the tie-level factors to $h_{\mathrm{top}}(\pi_{j,\sigma_j+i})^{P_{j,\sigma_j+i}}$ of order $P_{j,\sigma_j+i}$ ($i < t_j := s_j \dot- \sigma_j$), and clarified `(with threshold T_1 >= 17)`. |
| `res:P7.S7.R40.L46` | `Formalism.MainNotions.ColumnSystems.Pf.restTCore` | `DEVIATION` | Delegated solely to `res:P7.S7.R40.L38`(iii), inheriting the hypothesis "$G_{u,j}$ of multidegree $\le \deg(\mathcal L_{L,j})$ lying in $Y_{\mathsf K}(\mathcal L_{L,j}, J_j, \vartheta_j + N_1 e)$", which forces multidegree equal to $\deg(\mathcal L_{L,j})$ for nonzero $G_{u,j}$ (weaker than `TCoreAt`, which allows any $d_{u,j} \le \deg(\mathcal L_{L,j})$ with $G_{u,j} \in Y_{\mathsf K}((\epsilon_{L,j}, d_{u,j}), J_j, \vartheta_j + N_1 e)$). | Repaired both `res:P7.S7.R40.L38`(iii) and `res:P7.S7.R40.L46` to quantify $d_{u,j} \le \deg(\mathcal L_{L,j})$ and $G_{u,j} \in Y_{\mathsf K}((\epsilon_{L,j}, d_{u,j}), J_j, \vartheta_j + N_1 e)$ (and harmonized $\theta_{j,1} \to \theta_{j+1}$ in `L38`(iii)). |
| `res:P7.S7.R40` | `Formalism.L2.G.local_model_results` | `EXACT` | None; all 30 fields across `Loc6` (17), `Loc8` (12), and `ExtremalProjectorTools` (1) verified field-by-field (26 here, 4 in `R1`). | None. |
| `res:P7.S7.R40.R2` | `(NONE)` | `EXACT` | Non-Ledger `[Note]` remark; accurate after repairing `L34`--`L46`, preserves `\label{res:P7.S7.R40.R2}` for cross-file references. | None. |

### Verbatim `rhq.py` evidence for every `DEVIATION` and `WRONG`

- **`res:P7.S7.R40.L34` (`WRONG`) — `kap_core` and `rest2` require `0 ≤ Cm` and `0 < Ckap`:**
```lean
[theorem] Formalism.MainNotions.ColumnSystems.Pf.kap_core  (Formalism/SharpRestriction/GrowthBounds/BinomialRatio/KapCore.lean:10-96, dom=1)
    10| theorem kap_core {p k N N1 La Q c a b' Y CE1 CE2 Cm : ℝ} (hk : 1 ≤ k) (hY : 1 ≤ Y) (hN : 1 ≤ N) (hN1 : 1 ≤ N1)
    11|     (_hLa : 0 ≤ La) (hQ : 1 ≤ Q) (hc : 0 ≤ c) (hb : 0 < b') (hp : k ^ 2 * Y ^ 2 ≤ p)
    12|     (hLaNY : 8 * Real.log (N * Y) ≤ La) (hLak : La ≤ k) (hkb : k * b' ≤ a) (hLaY : La * Y * b' ≤ a)
    13|     (hHc : k ^ 3 * Q ^ 2 * c * Y ≤ b') (hHb : k ^ 3 * Q * Y ≤ b') (h1 : 0 ≤ CE1) (h2 : 0 ≤ CE2) (h3 : 0 ≤ Cm) :
    14|     Real.exp (-La / 8) + k * Q * (m0G4 Cm k N1 Q c + N1 * k) / b' + 1 / Y +
    15|         k * errorTermBound CE1 CE2 p k N1 Q c a b' La / a ≤ (Cm + 4 * CE1 + CE2 + 15) * (N1 / Y)
```

- **`res:P7.S7.R40.L36` (`DEVIATION`) — `lemma44_identity_of_raw_tail`, `InGen`, `FormAt`:**
```lean
[theorem] Formalism.MainNotions.ColumnSystems.Pf.lemma44_identity_of_raw_tail  (Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/Lemma44IdentityOfRawTail.lean:225-230, dom=6)
   225| theorem lemma44_identity_of_raw_tail {C0 CYb Cde Ck CD Cb CE1 CE2 Cc : ℝ} (hRT : RawTailAt1 C0 CYb Cde Ck CD Cb CE1 CE2 Cc)
   226|     (hK : KeptBLAt C0 CYb Cde Ck CD Cb CE1 CE2 Cc) : CoarseMultiplicityAtIdentity C0 CYb Cde Ck CD Cb CE1 CE2 Cc

    31| def InGen (O : Type) [CommRing O] [IsDomain O] (C0 CE1 CE2 mm : ℝ) (X : Loc) [NeZero X.m] (β : GlobalTheory X)
    32|     (s : Syms O C0 CE1 CE2 X) : Prop :=
    33|   ∀ j, s j ∈ genSet O (r := X.m)
    34|     (blockData X.p (X.seg C0 CE1 CE2 j) (segATop X.TT X.aT j) (segAPlus X.TT X.aT j) mm (β j))

    72|       (∀ β u, KeptAll C0 CE1 CE2 X β → FamOK O C0 CE1 CE2 Cm X β u →
    73|         InSSZ O C0 CE1 CE2 (X.m0 13) X β (s β u) ∧ InSSZ O C0 CE1 CE2 (X.m0 13) X β (s' β u)) ∧
    74|       ∀ β u β' u', KeptAll C0 CE1 CE2 X β → KeptAll C0 CE1 CE2 X β' →
    75|         FamOK O C0 CE1 CE2 Cm X β u → FamOK O C0 CE1 CE2 Cm X β' u' →
```

- **`res:P7.S7.R40.L40` (`WRONG`) — `pairN` uses truncated `Nat.sub`:**
```lean
    31| def pairN (i : ℕ) : ℤ := -(if h : r - s + i < r then lam ⟨r - s + i, h⟩ else 0)
```

- **`res:P7.S7.R40.L41` (`WRONG`) — `TieOK`, `OddV`, `cth_SSt`:**
```lean
[structure] Formalism.MainNotions.ColumnSystems.Pf.TieOK  (Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/BlockWithThresholds.lean:20-26, dom=1)
    20| structure TieOK (D : BlockData N) : Prop where
    21|   lt : ∀ i, D.T.pos i + 1 < N
    22|   inj : ∀ i i', D.T.pos i = D.T.pos i' → i = i'
    23|   sep : ∀ i i', D.T.pos i + 1 ≠ D.T.pos i'
    24|   uW : ∀ i, D.T.pos i ≠ (D.uPos : ℕ) ∧ D.T.pos i + 1 ≠ (D.uPos : ℕ)
    25|   vecE : ∀ i (h : D.T.pos i + 1 < N), D.LL.vec ⟨D.T.pos i + 1, h⟩ = false

[def] Formalism.MainNotions.ColumnSystems.Pf.OddV  (Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/ChainEmbInj.lean:134-137, dom=1)
   134| def OddV (D : BlockData N) : BVar N r D.T.t → Prop
   135|   | Sum.inl (a, _) => a ≠ Fin.castSucc D.uPos ∧ a ≠ Fin.last N
   136|   | Sum.inr (l, _) => l ≠ Fin.last D.T.t
```

- **`res:P7.S7.R40.L42` (`DEVIATION`) — `TestFlatAt1` quantifies `TT, aT, bT` and asserts `IsEdge p n' 1 e.dual` and `IsFlatTheta`:**
```lean
[def] Formalism.MainNotions.ColumnSystems.Pf.TestFlatAt1  (Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/PairedLiftAtOfIdentity.lean:11-40, dom=1)
    16|     ∀ (m : ℕ) (TT : Finset (Fin n')) (aT bT : Fin n' → ℕ), 1 ≤ m →
    17|     ∀ e : Edge W Qq (m + 1), IsEdge p n' 1 e →
...
    23|       (IsFlatTheta ι σ jO w φ TT aT bT h Θ ∧ e.src = colSpan W h ∧
    24|         IsEdgeBasis p 1 e (h * ((matQ φ (1 : Matrix (Fin (m + 1)) (Fin (m + 1)) (WF p n')))⁻¹).transpose)) ∧
    25|       (IsEdge p n' 1 e.dual ∧ IsFlatTheta ι σ jO w φ TT aT bT h' Θ' ∧ e.dual.src = colSpan W h' ∧
    26|         IsEdgeBasis p 1 e.dual (h' * ((matQ φ (1 : Matrix (Fin (m + 1)) (Fin (m + 1)) (WF p n')))⁻¹).transpose)) ∧
```

- **`res:P7.S7.R40.L45` (`WRONG`) — `lemmaRData`, `l2x`, `l2P`, `uTop`:**
```lean
    68|   fH := fun j i => hTop O X (l2x C0 CE1 CE2 mu X β j i) ^ l2P C0 CE1 CE2 mu X β j i
    69|   oH := fun j i => l2P C0 CE1 CE2 mu X β j i
    70|   dgH := fun j i l => l2P C0 CE1 CE2 mu X β j i * dgH (l2x C0 CE1 CE2 mu X β j i) l

[def] Formalism.MainNotions.ColumnSystems.Pf.l2x  (Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/SymFamilyWordEqHeadMulMonomial.lean:14-16, dom=1)
    14| def l2x (C0 CE1 CE2 mu : ℝ) (X : Loc) (β : GlobalTheory X) (j : Fin (numSeg X.TT)) (i : Fin (BDk C0 CE1 CE2 mu X β j).T.t) : X.TT :=
    15|   topOdd X j (uTop (X.seg C0 CE1 CE2 j) i)

[def] Formalism.MainNotions.ColumnSystems.Pf.l2P  (Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/SymFamilyWordEqHeadMulMonomial.lean:11-13, dom=1)
    11| def l2P (C0 CE1 CE2 mu : ℝ) (X : Loc) (β : GlobalTheory X) (j : Fin (numSeg X.TT)) (i : Fin (BDk C0 CE1 CE2 mu X β j).T.t) : ℕ :=
    12|   (X.seg C0 CE1 CE2 j).P X.p (uTop (X.seg C0 CE1 CE2 j) i)

[def] Formalism.MainNotions.G.uTop  (Formalism/SharpRestriction/GrowthBounds/ObjSeg.lean:186-187, dom=1)
   186| def uTop (S : SegData s) (l : Fin S.t) : Fin s := ⟨S.sigma + l, by have := l.2; unfold SegData.t at this; omega⟩
```

- **`res:P7.S7.R40.L46` (`DEVIATION`) — `TCoreAt` allows any `du j ≤ (L.LL j).deg` with `YCond` (depending only on `LL.vec`):**
```lean
    94|     ∀ (Gu : ∀ j, MvPolynomial (Fin (2 * segS X.TT j + 1) × Fin X.m) (KK O))
    95|       (du : ∀ j, Fin (2 * segS X.TT j + 1) → ℕ),
    96|       (∀ j, Gu j ∈ IntPol O (Fin (2 * segS X.TT j + 1) × Fin X.m)) →
    97|       (∀ j, Gu j ∈ Pol (KK O) X.m (du j)) → (∀ j a, du j a ≤ (L.LL j).deg a) →
    98|       (∀ j k, Gu j ∈ YCond (KK O) (r := X.m) (L.LL j) ((BDk C0 CE1 CE2 (mm + (n : ℝ) * ka1 X) X β j).T.J k)
    99|         ((BDk C0 CE1 CE2 (mm + (n : ℝ) * ka1 X) X β j).T.thr k + (((X.N1 * e : ℕ) : ℤ) : WithTop ℤ))) →
```

---

## PROOF REVIEW

All eight newly added lemmas (`res:P7.S7.R40.L39`--`L46`) present genuine mathematical proofs rather than disguised outlines, and all 23 `\LeanRef` pointers exist and match routine verifications or classical/traceability references. The findings below (before repair) are all repaired in place:

1. **Unit:** `res:P7.S7.R40.L34` | **Severity:** `blocker` (statement error, see `STATEMENT AUDIT` above).
   - **Issue:** Part (a) omitted $C_m \ge 0$ and $C_\kappa > 0$ for `(C2)` (`kap_core` requires `h3 : 0 ≤ Cm`, `rest2` requires `0 < Ckap`).
   - **Fix applied:** Added $C_m \ge 0, C_\kappa > 0$ in part (a); proof of `(a)` already matches.

2. **Unit:** `res:P7.S7.R40.L40` | **Severity:** `blocker` (statement error) + `major` (proof gaps/padding).
   - **Issue:** Statement used ill-defined $r - s + i < r$ for $N_i$ when $s > r$ (`pairN` uses `Nat.sub`). In proof `(b)`: Step 2 asserted $\mathrm{wdim}(\lambda) \le \prod_{t<r} \mathrm{sd}_r(\abs{\lambda_t})$ from the chain dimension identity without the $(2r+1)$-step positive/negative chain construction (`wdimUp_of`/`wuLL`); Step 3 omitted the factor-$2$ check $\max(\tilde c_{i_0},\widehat A_{i_0}) \le 2\max(c_{i_0},A_{i_0})$; Step 4 introduced an unexplained factor $(8a+\mathsf k)^{(2N_1+2)^2}$ absent from Steps 1 and 3 (artefact of `notKeptWt_of`'s redundant `hbig` padding). In proof `(c)`, delegated valid levels and margin-$m$ thresholds solely to `kept_blocks_holds` rather than also citing `kept_levels_hold` and `kept_thresholds_hold`.
   - **Verbatim Lean evidence:**
```lean
[theorem] Formalism.MainNotions.ColumnSystems.Pf.wdimUp_of  (Formalism/SharpRestriction/GrowthBounds/BinomialRatio/WdimUp.lean:183-194, dom=13)
   183| theorem wdimUp_of (hCD : ChainDimAt) : WdimUpAt := by
   184|   intro r _ lam hlam
   185|   have h := wu_single hCD (wuLL lam) _ (wu_chain lam hlam)
    41| def wuDeg {r : ℕ} (lam : Fin r → ℤ) (a : ℕ) : ℕ :=
    42|   if a < r then (wuLam lam a).toNat else if a < 2 * r then (-(wuLam lam (2 * r - 1 - a))).toNat else 0
```
   - **Fix applied:** Fixed $N_i$ to $(r\dot- s)+i$, added the $(2r+1)$-step chain construction in Step 2, added the factor-$2$ check in Step 3, simplified Step 4 directly to $(8a)^{4(N_1+1)^2} \le e^{32 N_1^2 \log a}$, and added `\LeanRef`s to `kept_levels_hold` and `kept_thresholds_hold` in `(c)`.

3. **Unit:** `res:P7.S7.R40.L41` | **Severity:** `blocker` (statement error) + `major` (two proof gaps).
   - **Issue:** Statement `(b)` omitted the five `TieOK` hypotheses and definition of `OddV`. Proof `(b)` wrote $X_v m' = \delta\,\widehat E_i + q_0$ (missing the minus sign when $v \in \{Z_i, S_i\}$: $Z_i S_i = \widehat E_i - \sum_c W_{i,c}E_{i,c}$) and cited `(cf. (Adm14)(i), proved directly for cth on letter polynomials)` even though `L41`(b) does not assume `(Adm14)`. Proof `(c)` Step 2 invoked multinomials $M'_x$ "over at most two coordinates per letter" without defining the reference exponent $\mu_0$ (`mu0F`).
   - **Verbatim Lean evidence:**
```lean
[def] Formalism.MainNotions.ColumnSystems.Pf.mu0F  (Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/LeadingExponentHomogeneous.lean:105-112, dom=1)
   105| def mu0F (b : SegBlock (segS X.TT j) X.m) : BV C0 CE1 CE2 X j → ℕ
   106|   | Sum.inl (a, c) => if c = 0 then Fin.lastCases (motive := fun _ => ℕ) (X.seg C0 CE1 CE2 j).bPlus
   107|       (fun a' => (segChain X.p (X.seg C0 CE1 CE2 j) (segATop X.TT X.aT j) b).deg a') a else 0
   108|   | Sum.inr (l, false) => Fin.lastCases (motive := fun _ => ℕ) (segAPlus X.TT X.aT j - b.oPlus)
   109|       (fun l' => coarseA X.p (X.seg C0 CE1 CE2 j) b (uTop (X.seg C0 CE1 CE2 j) l') -
   110|         b.o (uTop (X.seg C0 CE1 CE2 j) l')) l
   111|   | Sum.inr (_, true) => 0
```
   - **Fix applied:** Unfolded `TieOK` and `OddV` in `(b)`; gave the self-contained 4-line $\mathfrak{gl}_r$-commutator proof for $X^\alpha\partial^{(\beta)}$ on $Y_{\mathrm{Cond}}$ (valid in arbitrary characteristic) and fixed the sign $\pm q_0$ in proof `(b)`; defined $\mu_0$ explicitly in proof `(c)` Step 2.

4. **Unit:** `res:P7.S7.R40.L44` | **Severity:** `major` (proof errors).
   - **Issue:** Proof assigned lifted-letter positions $\theta_{j,0}, \pi_{j,i}, \theta_{j+1}$ with $z_S := \theta_{j+1}$, which fails monotonicity and positivity of $z_S - \mathrm{pos}$ on the wrap-around segment $j = \mathsf S - 1$ ($\theta_{j+1} = \theta_0 < \theta_{j,0}$); Lean (`ColDef.lean`) uses unwrapped positions $\theta_{j,0}$, $\theta_{j,0} + d_{j,i}$, and $z_S := \theta_{j,0} + G_j$. Proof also defined $J_c$ to contain $\{0\}$ "when $c \le \nu_S(2s_j+2)$", omitting $1 \le c$ (`Col.Jc`), which fails for $c \le 0$. Finally, proof asserted `SgVanish` and `plTanCol = SgW` for $\mu_P$ without explaining how they follow from `ColOK` and dominance (`SgVanish_of`, `plTanCol_eq_SgW`).
   - **Verbatim Lean evidence:**
```lean
    16| def posS (X : Loc) (j : Fin (numSeg X.TT)) : Fin (2 * segS X.TT j + 1 + 1) → ℤ :=
    17|   Fin.cons ((segStart X.TT j).val : ℤ) (fun a : Fin (2 * segS X.TT j + 1) =>
    18|     if h : (a : ℕ) < 2 * segS X.TT j then ((segStart X.TT j).val : ℤ) + ((segDists X.TT j).get (⟨(a : ℕ) / 2, by omega⟩ : Fin (segS X.TT j)) : ℕ)
    19|     else ((segStart X.TT j).val : ℤ) + (segG X.TT j : ℕ))
    25| def zS (X : Loc) (j : Fin (numSeg X.TT)) : ℤ := ((segStart X.TT j).val : ℤ) + (segG X.TT j : ℕ)

[def] Formalism.MainNotions.ColumnSystems.Pf.Col.Jc  (Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/SymbolEq.lean:12-14, dom=1)
    12| def Jc (nu : ℕ → ℤ) (N : ℕ) (c : ℤ) (I'' : Finset (Fin K)) : Finset (Fin (1 + K)) :=
    13|   joinI (fun _ => if 1 ≤ c ∧ c ≤ nu (N + 1) then ({0} : Finset (Fin 1)) else ∅) (fun _ => I'') c
```
   - **Fix applied:** Corrected positions to the unwrapped $\theta_{j,0}, \theta_{j,0}+d_{j,i}, z_S := \theta_{j,0}+G_j$, corrected $J_c$ to $1 \le c \le \nu_S(2s_j+2)$, and added the inductive justification of `SgVanish` and `plTanCol = SgW` with `\LeanRef`s to `SgVanish_of` and `plTanCol_eq_SgW`.

5. **Unit:** `res:P7.S7.R40.L45` | **Severity:** `blocker` (statement error) + `major` (proof errors).
   - **Issue:** Statement and proof both wrote the tie-level factors at $\pi_{j,i}$ with order $P_{j,i}$ instead of $\pi_{j,\sigma_j+i}$ with order $P_{j,\sigma_j+i}$ ($i < t_j := s_j \dot- \sigma_j$); statement used undefined $h_{\mathrm{top}}$; proof had a spurious $\sum$ in $Q_{j'}a_{0,j'}$ and described `rig_0` as only the start-coordinate remainders rather than also including the normal-degree-$0$ factors `rPl L j` of $\mathrm{std}_j(L)$.
   - **Verbatim Lean evidence:**
```lean
[def] Formalism.MainNotions.ColumnSystems.Pf.rig0  (Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/NdHomSingle.lean:15-17, dom=1)
    15| def rig0 (L : LvDat C0 CE1 CE2 mu X β) (a0 : Fin (numSeg X.TT) → ℕ) (j0 : Fin (numSeg X.TT)) : MonH X :=
    16|   ∑ j, (rPl L j + Finsupp.single ((topEnd X j, true), 0) (segAPlus X.TT X.aT j - (β j).oPlus - usedX X β a0 j0 (rot _ j)))
```
   - **Fix applied:** Defined $h_{\mathrm{top}}$ in the statement, fixed the tie index to $\sigma_j + i$ in statement and proof, removed the spurious $\sum$, and described `rig_0` accurately.

6. **Unit:** `res:P7.S7.R40.L46` (and `res:P7.S7.R40.L38`(iii)) | **Severity:** `major` (proof errors + inherited statement deviation).
   - **Issue:** Step 2 wrote $j_{u,i}$ instead of $j_{u,i-\sigma_j}$ for $i \ge \sigma_j$, repeated the self-contradictory $G_{u,j} \in Y_{\mathsf K}(\mathcal L_{L,j}, J_j, \vartheta_j + N_1 e)$ for $d_u \le \deg(\mathcal L_{L,j})$, omitted the binomial expansion of $(Z_l S_l)^{y_{0,\sigma_j+l}} = (\widehat E_l - W_{\sigma_j+l}\cdot E_{\sigma_j+l})^{y_{0,\sigma_j+l}}$ producing the tie shifts $m_l \le y_{0,\sigma_j+l}$, and used vague $O(\mathsf k+Qe)$ in Step 1.
   - **Verbatim Lean evidence:**
```lean
   149| theorem rowInc_le (S : SegData s) (LL : ChainLetters (2 * s + 1)) (J : ℕ) (ez : Fin s → Fin r → ℕ) (ax : Fin r → ℕ)
   150|     (k : Fin S.t → ℕ) (Qe : ℕ) (h1 : ∀ i, ∑ c, ez i c ≤ Qe) (h2 : ∑ c, ax c ≤ Qe) (h3 : ∀ l, k l ≤ Qe) :
   151|     ((∑ i, ((∑ c, ez i c : ℕ) : ℤ) * (vWt LL J (chW i) : ℤ)) + ((∑ c, ax c : ℕ) : ℤ) * (vWt LL J (chU s) : ℤ)) +
   152|       ∑ l, (k l : ℤ) * (pWt J (chW (uTop S l)) (chE (uTop S l)) : ℤ) ≤ ((s : ℤ) + 1) * Qe := by
```
   - **Fix applied:** Fixed `L38`(iii), `L46` statement, and `L46` Step 2 to $Y_{\mathsf K}((\epsilon_{L,j},d_{u,j}), J_j, \vartheta_j + N_1 e)$, fixed $j_{u,i-\sigma_j}$, made Step 1 shifts explicit, wrote out the binomial expansion over $m_l \le y_{0,\sigma_j+l}$, and tightened the `rowInc_le` bound to $(s_j+1)Qe \le (N_1+1)(\mathsf k+Qe)$.

7. **Units:** `res:P7.S7.R40.L36`, `res:P7.S7.R40.L42`, `res:P7.S7.R40.L38`(iii) | **Severity:** `minor` (3 minor notation/exposition issues).
   - **Issue:** Dual edge written $e^\vee$ instead of the file's notation $e^\sharp$ in `L36`(b) and `L42`(b); end place written $\theta_{j,1}$ instead of $\theta_{j+1}$ in `L38`(iii); `InGen`/`FormAt` phrasing in `L36` and `TestFlatAt1` quantification in `L42`(b).
   - **Fix applied:** Harmonized to $e^\sharp$ and $\theta_{j+1}$, and tightened statements as recorded in `STATEMENT AUDIT`.

---

## LEDGER REMARKS

none

---

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R40.L33`
- `res:P7.S7.R40.L34`
- `res:P7.S7.R40.L36`
- `res:P7.S7.R40.L38`
- `res:P7.S7.R40.L39`
- `res:P7.S7.R40.L40`
- `res:P7.S7.R40.L41`
- `res:P7.S7.R40.L42`
- `res:P7.S7.R40.L43`
- `res:P7.S7.R40.L44`
- `res:P7.S7.R40.L45`
- `res:P7.S7.R40.L46`
- `res:P7.S7.R40`
- `res:P7.S7.R40.R2`

---

## CHANGED BY THE REFEREE

res:P7.S7.R40.L34
res:P7.S7.R40.L36
res:P7.S7.R40.L38
res:P7.S7.R40.L40
res:P7.S7.R40.L41
res:P7.S7.R40.L42
res:P7.S7.R40.L45
res:P7.S7.R40.L46

---

## REQUESTS TO OTHER FILES

- `P16_S13_a.tex` and `label_index.tsv`: register the eight newly added labels `res:P7.S7.R40.L39`--`res:P7.S7.R40.L46`, and update `res:P7.S7.R40.R2` (now a non-Ledger `[Note]` remark).
- `P16_S15.tex`: remove `res:P7.S7.R40.R2` from the open-ledger table (`P7_S7_e` now has `0` open Ledger remarks).
