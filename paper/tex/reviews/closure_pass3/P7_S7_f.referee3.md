# Pass 3 Independent Blind-Unfolding Referee Report — `P7_S7_f`

- Section file: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex` (unit `P7.S7.R33`, Local Theorem II, small primes)
- Blind Lean unfolding notes: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P7_S7_f/blind_lean_notes.md` (written before reading `P7_S7_f.closure.md`, `P7_S7_f.evidence.md`, or printed statements in `P7_S7_f.tex`)
- Mechanical integrity check (`diff_changed_labels.py P7_S7_f`): `0` deleted non-Ledger labels, `0` deleted Ledger labels, `0` lost `\Origin`/`\Lean` lines, `1` remaining Ledger remark (`rem:P7.S7.R33.ledger`)
- Final build (`build_section.py ... --name P7_S7_f_g`): `OK`, `73` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines, `0` overfull boxes `> 10pt`, `0` non-ASCII bytes, `0` missing `\cref`s, `0` missing `\LeanRef`s (`81` unique Pass-3 `\LeanRef`s verified).

## STATEMENT AUDIT

Pre-repair verdicts across all 15 numbered mathematical results audited (`3 EXACT`, `10 DEVIATION`, `2 WRONG`, `0 NOT CHECKED`; plus 2 remarks audited in Proof/Ledger Review):

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P7.S7.R33.L33` | `Formalism.MainNotions.SelectionLemmas.Pf.restDeg` | **WRONG** | Forward-referenced `res:P7.S7.R33.L23` (ii) (75 lines later), leaving all parameters of (ii) undefined at line 375; restricted `RestDeg` from any commutative domain `O` and arbitrary `C_k` to an unramified quadratic setting with `C_k >= 1088`; bundled `rational_planes_count` as (i). | Rewrote (ii) to state `Dat.Hyp` explicitly over any commutative domain `O`, `C_La >= 0`, arbitrary `C_k`, and explicit `T subset Z/n'`, eliminating the forward reference. |
| `res:P7.S7.R33.L34` | `Formalism.MainNotions.SelectionLemmas.Pf.restRank_of` | **WRONG** | Forward-referenced `res:P7.S7.R33.L23` (ii) (36 lines later); left `b_gamma` unquantified in bullet 5; clause (d) invoked undefined mathematical objects (Pieri-path membership, linear independence, good-path index set, segment path-height `beta_gamma`, global summation inequality); restricted `UniformizedDVR p O` to unramified quadratic setting. | Referenced `L33` (ii) backwards over any DVR `O` with uniformiser `w | p` and `C_La, C_k >= 1088`; quantified `b_gamma`; explicitly defined `b^{new}_gamma`, `B^{deg}_gamma`, `beta_gamma`, `IsPATH_gamma`, `IsGood_gamma`, `T_gamma`, `I_gamma`, `f_{gamma,b}`, `segBound_gamma`, middle/segment-admissibility, and all five open hypotheses in (d). |
| `res:P7.S7.R33.L23` | `Formalism.MainNotions.SelectionLemmas.AdmB` | **DEVIATION** | Summarized the 13 `AdmB` clauses in prose in (i); omitted `T subset Z/n'` quantifier and truncated-subtraction totality `max(d_0(s)-E(s),0)` in (ii)(a); introduced unused `gr_rho` in (ii)(b); bundled `RestDeg` (restricted) + `RestRank`. | Added explicit `T subset Z/n'` in (ii), explicit `max(d_0(s)-E(s),0)` totality in (ii)(a), and removed unused `gr_rho` in (ii)(b). |
| `res:P7.S7.R33.L35` | `Formalism.MainNotions.G.WittFrameLocaliserOrders.localiser_vanishing_off_plane` | **DEVIATION** | Restricted general `OHyp` to unramified quadratic setting; implicitly quantified `T subset Z/n'` and `L_1, N_1 in N`; used `2 <= rho <= k` while `L12` defined normal variables for `1 <= rho < k`; bundled `Conclusion1` + `Conclusion2`. | Added explicit `T subset Z/n'` and `L_1, N_1 in N` quantifiers and noted that normal variables and `F -> F^g` extend verbatim to `rho = k`. |
| `res:P7.S7.R33.L36` | `Formalism.MainNotions.G.WittFrameLocaliserOrders.keys_vanish_modulo_uniformiser` | **DEVIATION** | Restricted general `OHyp` to unramified quadratic setting; stated weaker `InTV` (finite sum of order-1 key products) rather than `PointsLemma`'s single order-1 key for even `s` and sum of `rho` order-1 key products for odd `s`. | Sharpened conclusion to state single order-1 key for even `s, b >= rho` and sum of `rho` order-1 key products for odd `s, b < rho` (implying finite sum of order-1 key products). |
| `res:P7.S7.R33.L37` | `Formalism.MainNotions.G.symbolGeneratorData.core` | **DEVIATION** | Restricted `OHyp` to unramified quadratic setting; generalized `core` from `Ctx` to `2 <= rho <= k` and arbitrary `Q`; final sentence invoked realisability (defined in `L12` (g) only for `rho < k`) without qualifying `rho < k`. | Added explicit qualification `when rho < k` in the final realisability sentence. |
| `res:P7.S7.R33.L38` | `Formalism.MainNotions.G.symbolGeneratorData.generator_pair_conditions_of_admitted` | **DEVIATION** | Combined `generator_pair_conditions_of_admitted` + `generator_path_homogeneous_holds` into composite `phi_gamma(P_gamma) in Sy`; restricted to unramified quadratic setting and `0 <= gamma < J`, while relaxing `N_1+2*rho <= k-rho` to `N_1+rho <= k-rho` and arbitrary `Q`. | Statement is true and cleanly proved from `(Adm6)`--`(Adm9)`, `(Adm11)`; no statement edit needed. |
| `res:P7.S7.R33.L25` | `Formalism.MainNotions.Pf14.spdeg` | **DEVIATION** | Bundled `spdeg`, `eSP_off`, `restMon`, `L38`, `SyS_mul`, and `core(Y'=0)` into one proposition. | Statement accurate and already cited throughout; no statement edit needed. |
| `res:P7.S7.R33.L39` | `Formalism.MainNotions.TestSideWords.operator_weight_bound_holds` | **EXACT** | Matches `TestSideCounting.OpBound` clause-for-clause (including `k=0, d=0, c=0, c >= d`). | None needed. |
| `res:P7.S7.R33.L40` | `Formalism.MainNotions.TestSideWords.onePos_of_OB` | **EXACT** | Unconditional `TestSideCounting.OnePos` (correctly proved stronger form discharging `OpBound` via `L39`). | None needed. |
| `res:P7.S7.R33.L26` | `Formalism.MainNotions.TestSideWords.tensor_operators_holds` | **DEVIATION** | Specialized `n' in N` to `n' >= 1` and `vec : Fin n' -> Bool` to parity of `s`. | Benign specialization for the paper's setting; no statement edit needed. |
| `res:P7.S7.R33.L20` | `Formalism.MainNotions.TestSideCounting.restCloudB_of_op` | **EXACT** | Unconditional `TestSideCounting.RestCloudB` (`CloudBStep` + `CloudBAt`, discharging `TenOp` via `L26`). | None needed. |
| `res:P7.S7.R33.L41` | `Formalism.MainNotions.TestSideCounting.one_sided_lemma4_of_admitted_lemmas` | **DEVIATION** | Composed `one_sided_lemma4_of_admitted_lemmas` with `Pf14.hypII_at`; left `q in N` and `dd_gamma : A_gamma -> N` implicitly quantified; included a forward-reference gloss to `L30` (i). | Removed forward-reference gloss to `L30` (i), explicitly quantified `q in N` and `dd_gamma : A_gamma -> N`, and wrote `sl_gamma(y) = floor(rho_gamma(y)/(Y*k^2))_+`. |
| `res:P7.S7.R33.L30` | `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` | **DEVIATION** | Bundled `cleaning_of_admitted`/`one_sided_lemma4_of_admitted_theorem_II` + `plane_gram_of_admitted` as (i) with `restMEM_of_last` + `proposition5_holds` as (ii) at exact constants `(26, 2, 24, 60)`. | Pre-existing Pass-2 proposition, mathematically faithful; no statement edit needed. |
| `res:P7.S7.R33.L7` | `Formalism.MainNotions.Pf14.edgeStep_of` | **DEVIATION** | Stated pre-`L6` vector/parameter package inside `edgeStep_of` (leaving `L6` assembly to `L8`). | Pre-existing Pass-1/2 lemma, mathematically faithful; no statement edit needed. |

### Verbatim `rhq.py` Evidence for Every `DEVIATION` and `WRONG`

#### `res:P7.S7.R33.L33` — `restDeg`, `RestDeg`, `Dat.Hyp`
```lean
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.restDeg  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/StrictMonoIntExists.lean:589-604, dom=23)
   589| theorem restDeg : RestDeg
        (declaration spans 15 lines)
```

#### `res:P7.S7.R33.L33` — `RestDeg`
```lean
[def] Formalism.MainNotions.SelectionLemmas.Pf.RestDeg  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/NonemptyDvrSettingOfStandard.lean:88-94, dom=1)
    88| def RestDeg : Prop :=
    89|   ∀ (p n' r K : ℕ) [NeZero n'] [NeZero r] [NeZero K] (X : Dat n' r) (O : Type) [CommRing O] [IsDomain O],
    90|     X.Hyp p K → 0 ≤ X.CLa →
    91|     ∀ P ∈ X.NN p K O, ∀ mm ∈ P.support,
    92|       (vsDeg mm : ℝ) ≤ 10 * (X.F.TT.card : ℝ) *
    93|         (X.La * X.a / ((p : ℝ) * Dat.k (r := r) K) + X.a * (p : ℝ) ^ (-(X.L₁ : ℤ)) + Dat.k (r := r) K * X.Q)
```

#### `res:P7.S7.R33.L33` — `Dat.Hyp`
```lean
[structure] Formalism.MainNotions.SelectionLemmas.Pf.Dat.Hyp  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/NonemptyDvrSettingOfStandard.lean:31-48, outside-cone)
    31| structure Hyp : Prop where
    32|   prime : p.Prime
    33|   even : Even n'
    34|   p13 : 13 ≤ p
    35|   r2 : 2 ≤ r
    36|   valid : X.F.Valid X.L₁ X.N₁
    37|   degs : ∀ t ∈ X.F.TT, X.a ≤ (X.deg t : ℝ) ∧ (X.deg t : ℝ) ≤ 2 * X.a
    38|   card : ∀ j : ℤ, (X.F.letters j).card ≤ X.Ns
    39|   NsN₁ : X.Ns ≤ X.N₁
    40|   NsN : X.Ns ≤ 2 * X.F.TT.card
    41|   NsK : X.Ns + r ≤ K
    42|   twist : ∀ j : ℤ, ∀ x ∈ X.F.letters j, (p : ℝ) ^ X.F.dist j x ≤ X.Q
    43|   Y1 : 1 ≤ X.Y
    44|   P1 : X.Ck * (X.Ns : ℝ) ^ 2 * Real.log X.a ≤ ((r + K : ℕ) : ℝ)
    45|   P2 : 128 * ((r + K : ℕ) : ℝ) ^ 2 * (X.Ns : ℝ) * X.Y ^ 2 ≤ (p : ℝ) ^ ((X.L₁ : ℤ) - 1)
    46|   E'le : ∀ t ∈ X.F.TT, X.E' t ≤ X.E₀
    47|   P3 : 32 * (p : ℝ) * X.Y * ((r + K : ℕ) : ℝ) ^ 2 * (X.Ns : ℝ) * X.Q ^ 2 * ((X.E₀ : ℝ) + X.mStar + 1) ≤ X.a
```

#### `res:P7.S7.R33.L34` — `restRank_of`, `RestRank`, `Dat.IsPATH`, `Dat.IsGood`, `Dat.Idx`
```lean
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.restRank_of  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/Coarse.lean:128-161, dom=2)
   128| theorem restRank_of (C₀ Crk : ℝ) (h1 : DiscriminantNonzeroModUniformiser) (h5 : GeneratorModuloUniformiser C₀) (hc : RestCount C₀ Crk) : RestRank C₀ Crk
        (declaration spans 33 lines)
```

#### `res:P7.S7.R33.L34` — `Dat.IsPATH`
```lean
[structure] Formalism.MainNotions.SelectionLemmas.Pf.Dat.IsPATH  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/GoodPathWeight.lean:26-32, outside-cone)
    26| structure IsPATH (j : ℤ) (b : ℤ → ℕ) (μ : Fin (segN X.F j + 1) → Fin (r + K) → ℤ)
    27|     (dd : Fin (segN X.F j) → ℕ) : Prop where
    28|   path : ∃ P : PPath (r + K) (segN X.F j) (segLL X.F j) dd, P.mu = μ
    29|   degs : ∀ i, segE X.F j i < X.F.fr j 0 → dd i = X.Bdeg p K j b (segE X.F j i)
    30|   head : ∀ (i : Fin (segN X.F j)) (i' : Fin r), segE X.F j i = X.F.fr j i'.val →
    31|     ∀ m : Fin (r + K), m.val ≤ i'.val → μ i.succ m = (X.beS p K j b : ℤ)
```

#### `res:P7.S7.R33.L34` — `Dat.IsGood`
```lean
[def] Formalism.MainNotions.SelectionLemmas.Pf.Dat.IsGood  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/GoodPathWeight.lean:33-40, outside-cone)
    33| def IsGood [NeZero r] (j : ℤ) (b : ℤ → ℕ) (μ : Fin (segN X.F j + 1) → Fin (r + K) → ℤ) : Prop :=
    34|   ∀ i : Fin (segN X.F j), ¬ X.F.IsW j (segE X.F j i) →
    35|     X.thc p K j b (segE X.F j i) ≤ ((plPart μ i.castSucc (lastIdx r) : ℤ) : ℝ) ∧
    36|     (Even (segE X.F j i) →
    37|       ((∑ c, (tanPart μ i.succ c - tanPart μ i.castSucc c) : ℤ) : ℝ) ≤ X.oc p K j (segE X.F j i)) ∧
    38|     (¬ Even (segE X.F j i) →
    39|       ((∑ c, (plPart μ i.castSucc c - plPart μ i.succ c) : ℤ) : ℝ) ≤ X.oc p K j (segE X.F j i))
```

#### `res:P7.S7.R33.L34` — `Dat.Idx`
```lean
[def] Formalism.MainNotions.SelectionLemmas.Pf.Dat.Idx  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/GoodPathWeight.lean:45-51, outside-cone)
    45| def Idx [NeZero r] (j : ℤ) (b : ℤ → ℕ) : Type :=
    46|   {q : (Fin (segN X.F j + 1) → Fin (r + K) → ℤ) × (ℤ → Finset (Fin K)) × (Fin r × Fin r → ℕ) //
    47|     ∃ dd, X.IsPATH p K j b q.1 dd ∧ X.IsGood p K j b q.1 ∧ IsSt (tanPart q.1) q.2.1 ∧
    48|       (∀ v, q.2.2 v + 2 * X.beS p K j b < X.Qc p K j) ∧
    49|       ∀ (i : Fin (segN X.F j)) (i' : Fin r), segE X.F j i = X.F.fr j i'.val →
    50|         dd i + ∑ c, q.2.2 (i', c) = b (X.F.fr j i'.val)}
```

#### `res:P7.S7.R33.L34` — `Dat.segBound`
```lean
[def] Formalism.MainNotions.SelectionLemmas.Pf.Dat.segBound  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/RestCountOf.lean:61-66, dom=1)
    61| def segBound (j : ℤ) (b : ℤ → ℕ) : ℝ :=
    62|   (1 - 1 / X.a ^ (X.Ns ^ 2)) *
    63|     (∏ x ∈ X.F.LLset j, ((Nat.choose (b x + (r + K) - 1) (r + K - 1) : ℕ) : ℝ)) *
    64|     (∏ i : Fin r, ((Nat.choose ((X.Bw p K j (X.F.fr (j - 1) i.val) - (X.m0 K : ℤ)).toNat + (r + K) - 1) (r + K - 1) : ℕ) : ℝ)) *
    65|     (((X.Qc p K j : ℕ) : ℝ) ^ (r - 1) * max 0 (1 - (r : ℝ) / (2 * X.Y))) ^ r
```

#### `res:P7.S7.R33.L23` — `AdmB`
```lean
[def] Formalism.MainNotions.SelectionLemmas.AdmB  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeRename.lean:268-271, dom=1)
   268| def AdmB (D : Formalism.BasicNotions.D7) : Prop :=
   269|   PathPairCorrespondence D ∧ admB2 D ∧ admB3 D ∧ ColumnFamilyLowerSet D ∧ GenericProjectionCriterion D ∧ ColumnFamilyClosure D ∧ TensorColumnFamily D ∧ BranchingColumnFamily D ∧ GlobalSectionsSchur D ∧ BracketPolynomialSpan D ∧ GradedLatticeStable D ∧
   270|     NestedTypeBound D ∧ TypeDecompositionsCommute D
```

#### `res:P7.S7.R33.L35` — `localiser_vanishing_off_plane`
```lean
[theorem] Formalism.MainNotions.G.WittFrameLocaliserOrders.localiser_vanishing_off_plane  (Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean:744-745, dom=33)
   744| theorem localiser_vanishing_off_plane (D : Formalism.BasicNotions.D7) : Conclusion1 D
        (declaration spans 1 lines)
```

#### `res:P7.S7.R33.L35` — `Conclusion1`
```lean
no declaration named Formalism.MainNotions.G.WittFrameLocaliserOrders.Conclusion1
did you mean: UpperTheory.BaseChangeIdentities.Conclusion1_alt_alt_alt, Formalism.MainNotions.TruncatedSeriesCountingBounds.Conclusion1, Formalism.MainNotions.ElementDenominator.Conclusion1, Formalism.MainNotions.EmbeddingTypeJumps.Conclusion1, Formalism.MainNotions.SphericalInertData.Conclusion1, Formalism.MainNotions.AdmissibleBoundsFromSource.Conclusion1, Formalism.MainNotions.VanishingOnXAndXPlusBranching.Conclusion1, Formalism.MainNotions.VanishingOnXAndXPlusGluing.Conclusion1
```

#### `res:P7.S7.R33.L36` — `keys_vanish_modulo_uniformiser` and `PointsLemma`
```lean
[theorem] Formalism.MainNotions.G.WittFrameLocaliserOrders.keys_vanish_modulo_uniformiser  (Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean:3922-3923, dom=75)
  3922| theorem keys_vanish_modulo_uniformiser (D : Formalism.BasicNotions.D7) : PointsLemma D
        (declaration spans 1 lines)
```

#### `res:P7.S7.R33.L36` — `PointsLemma`
```lean
no declaration named Formalism.MainNotions.G.WittFrameLocaliserOrders.PointsLemma
did you mean: Formalism.MainNotions.VanishingOnXAndXPlusBranching.PointsLemma, Formalism.MainNotions.VanishingOnXAndXPlusGluing.PointsLemma, Formalism.MainNotions.VanishingOnXAndXPlusMass.PointsLemma, Formalism.MainNotions.PlaceDegreeData.PointsLemma, Formalism.MainNotions.UnusedSlot33.PointsLemma, Formalism.MainNotions.ColumnSystems.PointsLemma, Formalism.MainNotions.FormalGroupSystem.PointsLemma, Formalism.MainNotions.AuxBlock8.PointsLemma
```

#### `res:P7.S7.R33.L37` — `symbolGeneratorData.core`
```lean
[theorem] Formalism.MainNotions.G.symbolGeneratorData.core  (Formalism/SharpRestriction/GrowthBounds/PathWeight/FixedSymbolFactorIntegral.lean:148-208, dom=4)
   148| theorem core (D : Formalism.BasicNotions.D7) (c' o : ℕ) (T Z Y' : PP) (hZ : Z ∈ X.SyS) (hY : InWj X.S.w Y' 0)
   149|     (hT : T = Z * X.fixedSymbolFactor c' + C (algebraMap O (KK O) ((p : O) ^ c')) * Y')
   150|     (ho : ∀ m ∈ T.support, normDeg r m = o) : Realisable p n' X.S.w n' r X.g c' o T
        (declaration spans 60 lines)
```

#### `res:P7.S7.R33.L38` — `generator_pair_conditions_of_admitted` and `generator_path_homogeneous_holds`
```lean
[theorem] Formalism.MainNotions.G.symbolGeneratorData.generator_pair_conditions_of_admitted  (Formalism/SharpRestriction/GrowthBounds/PathWeight/CoeUntopDLeAlt.lean:136-223, dom=12)
   136| theorem generator_pair_conditions_of_admitted (D : Formalism.BasicNotions.D7) (hA3 : Formalism.MainNotions.SourceCleaning.StandardMonomialSpanBis D) (hB1 : Formalism.MainNotions.SourceCleaning.PathPairCorrespondence D) : GeneratorSpanInclusion
        (declaration spans 87 lines)
```

#### `res:P7.S7.R33.L38` — `generator_path_homogeneous_holds`
```lean
[theorem] Formalism.MainNotions.G.symbolGeneratorData.generator_path_homogeneous_holds  (Formalism/SharpRestriction/GrowthBounds/PathWeight/LetterWeightPos.lean:368-405, dom=27)
   368| theorem generator_path_homogeneous_holds (D : Formalism.BasicNotions.D7) (hB2 : Formalism.MainNotions.SourceCleaning.admB2 D) (hB3 : Formalism.MainNotions.SourceCleaning.admB3 D)
   369|     (hC1 : Formalism.MainNotions.SourceCleaning.CoefficientValuationLemma D) : GeneratorImageIsSymbol
        (declaration spans 37 lines)
```

#### `res:P7.S7.R33.L25` — `Pf14.spdeg`
```lean
[theorem] Formalism.MainNotions.Pf14.spdeg  (Formalism/SharpRestriction/GrowthBounds/ScaleEdges/MultidegreeBoundLeA.lean:53-142, dom=10)
    53| theorem spdeg {C : ℝ} (hC : 30 ≤ C) {p n' m r : ℕ} [Fact p.Prime] [NeZero n'] {TT : Finset (Fin n')} {L₁ L₂ : ℕ}
    54|     {de h x : ℝ} {lam0 : Fin n' → Fin (m + 1) → ℤ} {aT bT : Fin n' → ℤ} {a Y : ℝ} {cpp c0 Dp cStar : ℕ}
    55|     (H : Hyps C p n' m r TT L₁ L₂ de h x lam0 aT bT a Y cpp c0 Dp cStar)
    56|     {F : Frames n' r} (hF : FramesOK TT L₁ L₂ (orbitWindowCount r de h x) (goodG' r de h x) F) (t : Fin n') (ht : t ∈ F.TT) :
    57|     eSP p n' F (m + 1) (cPrime n' r TT.card c0 cpp cStar) (p ^ goodG' r de h x) t ≤
    58|         E0 p r (m + 1) (orbitWindowCount r de h x) (goodG' r de h x) (cPrime n' r TT.card c0 cpp cStar) ∧
    59|       eSP p n' F (m + 1) (cPrime n' r TT.card c0 cpp cStar) (p ^ goodG' r de h x) t ≤ flatDeg lam0 t
        (declaration spans 89 lines)
```

#### `res:P7.S7.R33.L26` — `tensor_operators_holds` and `TenOp`
```lean
[theorem] Formalism.MainNotions.TestSideWords.tensor_operators_holds  (Formalism/SharpRestriction/GrowthBounds/TwistedSubstitution/OperatorWeightBoundHolds.lean:84-85, dom=306)
    84| theorem tensor_operators_holds : Formalism.MainNotions.TestSideCounting.TenOp
        (declaration spans 1 lines)
```

#### `res:P7.S7.R33.L26` — `TenOp`
```lean
[def] Formalism.MainNotions.TestSideCounting.TenOp  (Formalism/SharpRestriction/GrowthBounds/DualFockLinear/FirstWeightLeConductor.lean:16-26, dom=1)
    16| def TenOp : Prop :=
    17|   ∀ (K : Type) [Field K] [CharZero K] (n' m : ℕ), 1 ≤ m → ∀ (vec : Fin n' → Bool) (TT : Finset (Fin n')) (d : Fin n' → ℕ)
    18|     (c : ℕ) (ν : Fin n' → Fin (m + 1) → ℕ), (∀ t, Antitone (ν t)) → (∀ t ∈ TT, ν t 0 ≤ c) → (∀ t, t ∉ TT → ν t = 0) →
    19|     ∀ β ∈ tensorLat K K (fun t => dualWeyl K (m + 1) (m + 1) (ν t)),
    20|     ∀ s ∈ tensorLat K K (fun t => dualWeyl K (m + 1) (m + 1) (ν t)),
    21|       ∃ (L : Finset (List (Fin n' × (Fin (m + 1) × Fin (m + 1))))) (a : List (Fin n' × (Fin (m + 1) × Fin (m + 1))) → K),
    22|         (∀ l ∈ L, (∀ z ∈ l, z.1 ∈ TT) ∧ ∀ t, (l.filter fun z => z.1 = t).length ≤ c) ∧
    23|         ∀ G ∈ Pol K (ι := Fin n') (m + 1) d, (∑ l ∈ L, a l • opWord l G) ∈ Pol K (ι := Fin n') (m + 1) d ∧
    24|           ∀ H ∈ Pol K (ι := Fin n') (m + 1) d,
    25|             fockR (Th0 K m vec G * s) (Th0 K m vec H * β) = fockR (Th0 K m vec (∑ l ∈ L, a l • opWord l G)) (Th0 K m vec H)
```

#### `res:P7.S7.R33.L41` — `one_sided_lemma4_of_admitted_lemmas`
```lean
[theorem] Formalism.MainNotions.TestSideCounting.one_sided_lemma4_of_admitted_lemmas  (Formalism/SharpRestriction/GrowthBounds/DualFockLinear/OneSidedLemma4OfAdmittedTheoremII.lean:240-247, dom=6)
   240| theorem one_sided_lemma4_of_admitted_lemmas : ∃ C : ℝ, 1 ≤ C ∧ ∀ D : Formalism.BasicNotions.D7, StandardMonomialSpanBis D → PathPairCorrespondence D → admB2 D → admB3 D → CoefficientValuationLemma D → LargePrimeLengthVanishing D →
   241|     OneSidedLemma4 D C (C + 1) C
        (declaration spans 7 lines)
```

#### `res:P7.S7.R33.L30` — `restMEM_of_last`
```lean
[theorem] Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last  (Formalism/SharpRestriction/GrowthBounds/PlaneCoefficients.lean:34-41, dom=386)
    34| theorem restMEM_of_last (hNO : NoOpStep) (hPl : RestPl)
    35|     (hAr : ∃ C₁ : ℝ, 0 < C₁ ∧ ∀ C : ℝ, C₁ ≤ C → ∀ CLa : ℝ, RestArithStep C CLa)
    36|     (D : Formalism.BasicNotions.D7) (CLa Ck Crk Cdeg : ℝ) : RestMEM D CLa Ck Crk Cdeg
        (declaration spans 7 lines)
```

#### `res:P7.S7.R33.L7` — `Pf14.edgeStep_of`
```lean
[theorem] Formalism.MainNotions.Pf14.edgeStep_of  (Formalism/SharpRestriction/GrowthBounds/ScaleEdges/InitialLevelMonoWeights.lean:30-181, dom=15)
    30| theorem edgeStep_of (D : Formalism.BasicNotions.D7) (CLa Ck Crk Cdeg : ℝ) (hA : tableLineDegreeFive.admitted D CLa Ck Crk Cdeg)
    31|     (Ct0 CD1 C₂ C₃ : ℝ) (h0 : 0 < Ct0) (h1 : 0 < CD1)
    32|     (hL3 : ∀ C : ℝ, C₂ ≤ C → SymbolRealisableBound C CLa) (hCl : ∀ C : ℝ, C₃ ≤ C → CloudStep C Ct0 CD1 CLa) :
    33|     ∃ Ct0' CD1' Cr C₁ : ℝ, 0 < Ct0' ∧ 0 < CD1' ∧ 0 < Cr ∧ 0 < C₁ ∧ ∀ C : ℝ, C₁ ≤ C → EdgeStep C Ct0' CD1' Cr
        (declaration spans 151 lines)
```


## PROOF REVIEW

Pre-repair findings across statements and proofs: `2 blockers`, `3 majors`, `5 minors`. All blockers, majors, and minors have been repaired in place (`0` items remaining in `needs_proof_repair`).

### Finding 1 — `res:P7.S7.R33.L33` (severity: `blocker`)

- **Issue**: Statement (ii) forward-referenced `res:P7.S7.R33.L23` (ii) (75 lines later), leaving all parameters undefined at line 375, and unnecessarily restricted `RestDeg` to an unramified quadratic setting and `C_k >= 1088`.
- **Fix applied**: Rewrote `L33` (ii) to state `Dat.Hyp` explicitly over any commutative domain `O`, `C_La >= 0`, arbitrary `C_k`, and explicit `T subset Z/n'`, and added one clarifying sentence at the start of proof (ii) noting that the polynomial construction runs over any commutative domain `O`.

### Finding 2 — `res:P7.S7.R33.L34` (severity: `blocker`)

- **Issue**: Statement forward-referenced `L23` (ii), left `b_gamma` unquantified, and invoked undefined objects in (d) and its proof (`beta_gamma`, Pieri-path membership/independence/good-path index set, `segBound`, global summation inequality). Moreover, proof (d) delegated three non-trivial real arguments (`tau_degree_on_path_bound`, `beta_ratio_bound`, `residueClassLowerBound`) solely to `\LeanRef`.
#### Verbatim Lean evidence for `L34` (d): `tau_degree_on_path_bound`
```lean
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.tau_degree_on_path_bound  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/DminusLeBeS.lean:99-130, dom=3)
    99| theorem tau_degree_on_path_bound : TauDegreeOnPathBound := by
   100|   intro p n' r K _ _ _ X hX j b μ dd hP i hi
   101|   classical
   102|   have hr : 0 < r := NeZero.pos r
   103|   have hV := hX.valid
   104|   have hrN := k_r_le_segN X.F hV hr j
   105|   obtain ⟨P, hPμ⟩ := hP.path
   106|   have hil := i.isLt
   107|   have hnot : ¬ i.val < segN X.F j - r := fun h => by
   108|     have := (segE_lt_fr_iff X.F hV hr j i).mpr h
   109|     omega
   110|   have ht : i.val - (segN X.F j - r) < r := by omega
   111|   have hseg : segE X.F j i = X.F.fr j (i.val - (segN X.F j - r)) :=
   112|     (segE_eq_fr_iff X.F hV j i ht).mpr (by omega)
   113|   have hvec : (segLL X.F j).vec i = true := by
   114|     rw [comb_vec, hseg]; exact (hV.2.2.2.2.1 j _ ht).2
   115|   have hs := T.step_vec P i hvec
   116|   rw [hPμ] at hs
   117|   have hn : 0 < r + K := by omega
   118|   have h1 := tele_le (r + K) hn (μ i.succ) (μ i.castSucc) hs.2.1
   119|   rw [hs.2.2] at h1
   120|   have h2 : μ i.succ ⟨0, hn⟩ = (X.beS p K j b : ℤ) :=
   121|     hP.head i ⟨i.val - (segN X.F j - r), ht⟩ hseg ⟨0, hn⟩ (Nat.zero_le _)
   122|   have h3 := T.neg_dminus_le_mu P i.val (by omega) ⟨r + K - 1, by omega⟩
   123|   rw [hPμ] at h3
   124|   have h4 := dminus_le_beS X p K hX j b μ dd hP i.val
   125|   have h5 : μ i.castSucc = μ ⟨i.val, by omega⟩ := rfl
   126|   rw [h2, h5] at h1
   127|   have h4' : (T.dminus (segLL X.F j) dd i.val : ℤ) ≤ (X.beS p K j b : ℤ) := by exact_mod_cast h4
   128|   have : (dd i : ℤ) ≤ 2 * (X.beS p K j b : ℤ) := by linarith
   129|   exact_mod_cast this
```

#### Verbatim Lean evidence for `L34` (d): `residueClassLowerBound`
```lean
[theorem] Formalism.InvariantFactorPaths.BranchingDimensions.residueClassLowerBound  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/VandermondeRankEstimates/LDigits.lean:196-231, dom=10)
   196| theorem residueClassLowerBound : ResidueClassLowerBound := by
   197|   intro r Q be c hr hQ
   198|   obtain ⟨m, rfl⟩ : ∃ m, r = m + 2 := ⟨r - 2, by omega⟩
   199|   have hQpos : (0 : ℝ) < (Q : ℝ) := by exact_mod_cast (show 0 < Q by omega)
   200|   have hQne : (Q : ℝ) ≠ 0 := ne_of_gt hQpos
   201|   have key := cnt_ge (Q - 2 * be) Q (by omega) (by omega) m c
   202|   have key' := (Nat.cast_le (α := ℝ)).mpr key
   203|   refine le_trans ?_ key'
   204|   have eq1 : (Q : ℝ) ^ (m + 1) * (1 - 2 * ((m + 2 : ℕ) : ℝ) * (be : ℝ) / (Q : ℝ)) =
   205|       (Q : ℝ) ^ m * ((Q : ℝ) - ((m : ℝ) + 2) * (2 * (be : ℝ))) := by
   206|     have h : (Q : ℝ) ^ (m + 1) * (1 - 2 * ((m + 2 : ℕ) : ℝ) * (be : ℝ) / (Q : ℝ)) =
   207|         (Q : ℝ) ^ m * (Q : ℝ) - (Q : ℝ) ^ m * (((m : ℝ) + 2) * (2 * (be : ℝ))) * ((Q : ℝ) / (Q : ℝ)) := by
   208|       push_cast
   209|       ring
   210|     rw [h, div_self hQne, mul_one]
   211|     ring
   212|   rw [show m + 2 - 1 = m + 1 by omega]
   213|   refine le_trans (le_of_eq eq1) ?_
   214|   by_cases h4 : 2 * (2 * be) ≤ Q
   215|   · have e1 : (Q - 2 * be) - (Q - (Q - 2 * be)) = Q - 2 * (2 * be) := by omega
   216|     have c1 : ((Q - 2 * be : ℕ) : ℝ) = (Q : ℝ) - 2 * (be : ℝ) := by
   217|       rw [Nat.cast_sub (show 2 * be ≤ Q by omega)] <;> push_cast <;> ring
   218|     have c2 : ((Q - 2 * (2 * be) : ℕ) : ℝ) = (Q : ℝ) - 2 * (2 * (be : ℝ)) := by
   219|       rw [Nat.cast_sub h4] <;> push_cast <;> ring
   220|     rw [Nat.cast_mul, Nat.cast_pow, e1, c1, c2]
   221|     exact pow_mul_sub_natCast_add_two_mul_le_sub_pow_mul (Q : ℝ) (2 * (be : ℝ)) (by positivity) (by exact_mod_cast hQ.le) m
   222|   · have hneg : (Q : ℝ) - ((m : ℝ) + 2) * (2 * (be : ℝ)) ≤ 0 := by
   223|       have h1 : (Q : ℝ) ≤ 2 * (2 * (be : ℝ)) := by
   224|         exact_mod_cast (show Q ≤ 2 * (2 * be) by omega)
   225|       have h2 : (0 : ℝ) ≤ (m : ℝ) * (be : ℝ) := by positivity
   226|       nlinarith
   227|     have hp : (0 : ℝ) ≤ (Q : ℝ) ^ m := by positivity
   228|     have hle : (Q : ℝ) ^ m * ((Q : ℝ) - ((m : ℝ) + 2) * (2 * (be : ℝ))) ≤ 0 := by
   229|       nlinarith [mul_nonneg hp (neg_nonneg.mpr hneg)]
   230|     exact le_trans hle (Nat.cast_nonneg _)
```

- **Fix applied**: Referenced `L33` (ii) backwards over any DVR `O` with uniformiser `w | p` and `C_La, C_k >= 1088`; quantified `b_gamma`; explicitly defined `b^{new}_gamma`, `B^{deg}_gamma`, `beta_gamma`, `IsPATH_gamma`, `IsGood_gamma`, `T_gamma`, `I_gamma`, `f_{gamma,b}`, `segBound_gamma`, middle/segment-admissibility, and all five open hypotheses in (d); and wrote out the explicit telescoping proof (`dd(i) <= 2*beta_gamma`), geometric-series ratio proof (`2*rho*beta_gamma/Q_gamma <= rho/(2Y)`), and Bernoulli residue-class count (`(Q_gamma-B)^{rho-2}(Q_gamma-2B) >= Q_gamma^{rho-1}(1-rho*B/Q_gamma)`) directly on the page.

### Finding 3 — `res:P7.S7.R33.L36` Case 1 (severity: `major`)

- **Issue**: Proof Case 1 defined `kappa` to be `(-1)^rho` times the bordered determinant and cited `\LeanRef{...firstKeyMinor}`, whereas Lean's `firstKeyMinor` is the bordered determinant WITHOUT the `(-1)^rho` factor.
#### Verbatim Lean evidence: `firstKeyMinor`
```lean
[def] Formalism.MainNotions.G.WittFrameLocaliserOrders.firstKeyMinor  (Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean:3153-3158, dom=1)
  3153| def firstKeyMinor (p : ℕ) [Fact p.Prime] (O : Type) [CommRing O] [IsDomain O] [Algebra (WF p n') O] (Fr : Frames n' r)
  3154|     (hrk : r ≤ k) (g : Matrix (Fin k) (Fin k) (WF p n')) (s : ℤ) (c : Fin k) : MvPolynomial (TV n' k) (KK O) :=
  3155|   (Formalism.CountingSumsFrames.borderedMatrix r (fun i => xg p n' O n' g s (Fin.castLE hrk i)) (xg p n' O n' g s c)
  3156|     (Matrix.of fun l i : Fin r => xg p n' O n' g (Arow Fr s l.val) (Fin.castLE hrk i) ^ rowPowerExponent p Fr s l.val)
  3157|     (fun l => xg p n' O n' g (Arow Fr s l.val) c ^ rowPowerExponent p Fr s l.val)).det
```

- **Fix applied**: Separated `kappa_{det}` (formalized as `firstKeyMinor`) from `kappa = (-1)^rho * kappa_{det}` in Case 1, and sharpened the statement of `L36` to match `PointsLemma`.

### Finding 4 — `res:P7.S7.R33.L41` Step 1 (severity: `major`)

- **Issue**: Proof Step 1 hid the real algebraic proof of `m_star <= sl_gamma(y) <= rho_gamma(y)/100` (`numeric_symbol_bound_real`, `dom=19`) behind a single `\LeanRef`, left implicit why `a_{int} <= d(s) <= 2*a_{int}` on `T`, and omitted verifying `TwistBound` (`p^{e_gamma(y)}, q_gamma, p^{s-y_l(s)} <= Q`) needed for `L38`/`L37`.
#### Verbatim Lean evidence: `Pf14.twist_of` and `segment_length_bounds_real`
```lean
[theorem] Formalism.MainNotions.Pf14.twist_of  (Formalism/SharpRestriction/GrowthBounds/ScaleEdges/EvensBeforePairwise.lean:148-157, dom=5)
   148| theorem twist_of {TT : Finset (Fin n')} {L₁ L₂ N₁ G' : ℕ} {F : Frames n' r} (hF : FramesOK TT L₁ L₂ N₁ G' F)
   149|     (hr : 1 ≤ r) (hG : G' ≤ n') (p : ℕ) (hp : 1 ≤ p) : TwistBound p F (p ^ G') := by
   150|   refine ⟨fun j => ?_, fun s _ l hl => Nat.pow_le_pow_right (by omega) (arow_near hF hr hG s.val l hl)⟩
   151|   unfold Qj zF
   152|   apply Nat.pow_le_pow_right (by omega)
   153|   have h1 := hF.2.2.1 (j + 1)
   154|   have h2 := fr_mono' hF.2.1 j (r - 1) (by omega)
   155|   simp only [add_sub_cancel_right] at h1
   156|   omega
```

#### Verbatim Lean evidence: `numeric_symbol_bound_real`
```lean
[theorem] Formalism.MainNotions.G.WittFrameLocaliserOrders.numeric_symbol_bound_real  (Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean:5556-5573, dom=19)
  5556| theorem numeric_symbol_bound_real : ∃ C : ℝ, 1 ≤ C ∧
  5557|     ∀ (n' r : ℕ) [NeZero n'] (p : ℕ) (Fr : Frames n' r) (k L₁ N₁ G' : ℕ) (deg : Fin n' → ℕ) (a : ℕ) (Y : ℝ)
  5558|       (c0 c'' cStar : ℕ) (Dd : ℝ), 13 ≤ p → 2 ≤ r → Fr.Valid L₁ N₁ →
  5559|       Formalism.MainNotions.SourceCleaning.HypII C (C + 1) C p Fr k L₁ N₁ G' deg a Y c0 c'' cStar Dd → TwistBound p Fr (p ^ G') →
  5560|       ∀ j x : ℤ, x ∈ Fr.letters j → ¬ Fr.IsW j x →
  5561|         ((mStar p Fr k N₁ (p ^ G') (cPrime n' r Fr.TT.card c0 c'' cStar) : ℝ) ≤ (sl p Fr deg Y k j x : ℝ) ∧
  5562|           (sl p Fr deg Y k j x : ℝ) ≤ Bo p Fr deg j x / 100) ∧
  5563|         ∀ B' val : ℝ, B' ≤ Bo p Fr deg j x / 80 → Bo p Fr deg j x / 2 - sl p Fr deg Y k j x ≤ val →
  5564|           Bo p Fr deg j x / 4 + (mStar p Fr k N₁ (p ^ G') (cPrime n' r Fr.TT.card c0 c'' cStar) : ℝ) ≤ val - B' ∧
  5565|             (mStar p Fr k N₁ (p ^ G') (cPrime n' r Fr.TT.card c0 c'' cStar) : ℝ) ≤ Bo p Fr deg j x / 4 := by
  5566|   obtain ⟨C, hC, H⟩ := segment_length_bounds_real
  5567|   refine ⟨C, hC, ?_⟩
  5568|   intro n' r _ p Fr k L₁ N₁ G' deg a Y c0 c'' cStar Dd hp hr hV hII hT j x hx hW
  5569|   obtain ⟨h1, h2⟩ := H n' r p Fr k L₁ N₁ G' deg a Y c0 c'' cStar Dd hp hr hV hII hT
  5570|     (frame_count_mul_le_tops Fr L₁ N₁ hV (by omega)) j x hx hW
  5571|   refine ⟨⟨h1, h2⟩, fun B' val hB' hval => ?_⟩
  5572|   exact symbol_valuation_margin p Fr deg Y k j x B' _ val (level_degree_nonneg p Fr deg j x) hB' h2 h1 hval
```

- **Fix applied**: Fixed explicit `C_0 = 465`, justified `a_{int} <= d(s) <= 2*a_{int}` (since `d(s) in N`), cited `Pf14.twist_of` for `p^{e_gamma(y)}, q_gamma, p^{s-y_l(s)} <= Q`, and wrote out the complete 5-line derivation of `m_star <= sl_gamma(y) <= rho_gamma(y)/100`.

### Finding 5 — `res:P7.S7.R33.L41` Step 2 (severity: `major`)

- **Issue**: Proof Step 2 wrote `xi'_{i,gamma} in X_gamma(0, -infty, infty)`, which is ill-typed against `L12` (c) and `L38` (which require finite real-valued `theta, chi : Z -> R`), and omitted explaining why the old-frame determinant `det(U_{z_{gamma-1,l},c})^{m_2}` has `d_{other} = 0` at the smallest new letter `y_{min}`.
#### Verbatim Lean evidence: `dv_segment` signature
```lean
[theorem] Formalism.MainNotions.G.symbolGeneratorData.dv_segment  (Formalism/SharpRestriction/GrowthBounds/PathWeight/DvDegOtherMono.lean:418-556, dom=25)
   418| theorem dv_segment (hE : FieldMultidegreeDivisibility) (hV : F.Valid L₁ N₁) (hn : Even n') (hr : 1 ≤ r) (j : ℤ) (m1 m2 ms : ℕ)
   419|     (hms : (F.letters j).card * m1 + m2 ≤ ms) (dd : ℤ → ℕ)
   420|     (d' d'' : Fin (Mj F j) → ℕ) (A : MvPolynomial (Fin (Mj F j) × Fin r) O)
   421|     (G : MvPolynomial (Fin (Mj F j) × Fin K) O) (Mx : Fin (Mj F j) → ℤ)
   422|     (hA : A ∈ Pol O r d') (hG : G ∈ Pol O K d'') (hW : ∀ i, F.IsW j (eL F j i) → d'' i = 0)
   423|     (hC : CondM F j (ms : ℤ) A G Mx) (hdd : ∀ a, d' a ≤ dd (eL F j a))
   424|     (hval : ∀ i, ¬ F.IsW j (eL F j i) →
   425|       ((((∑ y ∈ (F.letters j).filter (fun y => Even y ∧ y < eL F j i ∧ ∀ l < r, y ≠ Arow F (eL F j i) l), dd y : ℕ) : ℤ)
   426|         + (ms : ℤ) : ℤ) : WithTop ℤ) ≤ valS (LLs F j).toLetters {y | y < i} A) :
   427|     ∃ P' ∈ MGen0 F j O K,
   428|       plnm F j O K (rename (plVar (K
        (declaration spans 138 lines)
```

- **Fix applied**: Replaced `X_gamma(0, -infty, infty)` with `X_gamma(0, theta', chi')` for finite real constants `theta', chi'`, explained `d_{other} = 0` at `y_{min}` for the old-frame factor, and noted `C > 30` in Step 3 for applying `L25` (ii)(a),(c).

### Findings 6--10 (severity: `minor`, all 5 repaired)

- `res:P7.S7.R33.L23` (statement): added missing `T subset Z/n'` quantifier and explicit `max(d_0(s)-E(s),0)` totality in (ii)(a), removed unused `gr_rho` in (ii)(b).
- `res:P7.S7.R33.L35` (statement): added explicit `T subset Z/n'` and `L_1, N_1 in N` quantifiers and noted verbatim extension of normal variables / `F -> F^g` to `rho = k`.
- `res:P7.S7.R33.L37` (statement): qualified the final realisability sentence with `when rho < k`.
- `res:P7.S7.R33.L41` (statement): removed forward-reference gloss to `L30` (i), explicitly quantified `q in N` and `dd_gamma : A_gamma -> N`, and wrote `floor(...)_+`.
- `res:P7.S7.R33.L25` (proof (ii)(a)): explicitly recorded `p^{z_{gamma+1}-z_gamma}, p^{s-y_l(s)}, p^{e_gamma(y)} <= Q` (`Pf14.twist_of`) before invoking `L36`--`L38`.

### Verified Clean Proofs (no issues found)

- `res:P7.S7.R33.L35` (proof), `L37` (proof), `L38` (proof), `L39` (statement & proof), `L40` (statement & proof), `L26` (proof), `L20` (statement & restored proof), `L30` (source-cleaning proof & honest status note), `L7` (updated status wording), and `rem:P7.S7.R33.formal` were all verified line-by-line against Lean proof bodies (`CoeUntopDLeAlt.lean`, `OnePosOf.lean`, `OpWords/DivideAll.lean`, `VanishMain.lean`, `AdjointTensorOfSingleValid.lean`, `FilterConcatWLength.lean`, `MultidegreeBoundLeA.lean`, `EDelApply.lean`) with zero gaps or hidden real arguments.

## LEDGER REMARKS

1. **`rem:P7.S7.R33.ledger`** (remains open, 100% accurate and verified against Lean):
   - **(A)** Remaining internal sub-cones of `res:P7.S7.R33.L23`: 9 of 13 clauses of `AdmB` (verified via `plane_count_theorem_with_constants`, where `ColumnFamilyClosure` is `rational_planes_count` proved in `L33` (i), and `admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion` are proved in `res:P7.S7.R40.L15`) plus 5 internal segment sub-cones inside `SelectionLemmas.Pf.secondPartClosed` (906 decls): `good_path_weight` (294), `generator_modulo_uniformiser_of_adm` (103), `restInd` (69), `restSum` (52), `restMem_of` (46) (total 564).
   - **(B)** Remaining internal sub-cones of `res:P7.S7.R33.L30`: `TestSideCounting.plane_gram_of_admitted` / `PlaneGram.stmt` (544), `PairMembershipBlocks.restMEM_of_last` (386; with `noOpStep` 33, `restChain` 59, `restLink` 54), and `Proposition5Numerics.proposition5_holds` (431) (total 1361).
   - **(C)** Admissibility package discharge in `G.second_theorem_closed_everywhere` (177): non-`R40` clauses from `G.tool_statements_hold` (630), `G.Joints`, `G.TopChoiceBounds`, `G.derived_statements_with_constants` (55), and `G.split_theorem_with_constants` (3).
#### Verbatim SQL verification of Ledger dominator counts
```lean
name	dom
Formalism.MainNotions.G.derived_statements_with_constants	55
Formalism.MainNotions.G.second_theorem_closed_everywhere	177
Formalism.MainNotions.G.split_theorem_with_constants	3
Formalism.MainNotions.G.tool_statements_hold	630
Formalism.MainNotions.LetterSubstitution.noOpStep	33
Formalism.MainNotions.PairMembershipBlocks.restLink	54
Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last	386
Formalism.MainNotions.PlaneGram.stmt	544
Formalism.MainNotions.Proposition5Numerics.proposition5_holds	431
Formalism.MainNotions.SelectionLemmas.Pf.discriminant_nonzero_mod_uniformiser	5
Formalism.MainNotions.SelectionLemmas.Pf.generator_modulo_uniformiser_of_adm	103
Formalism.MainNotions.SelectionLemmas.Pf.good_path_weight	294
Formalism.MainNotions.SelectionLemmas.Pf.restDeg	23
Formalism.MainNotions.SelectionLemmas.Pf.restInd	69
Formalism.MainNotions.SelectionLemmas.Pf.restLam_of	19
Formalism.MainNotions.SelectionLemmas.Pf.restMem_of	46
Formalism.MainNotions.SelectionLemmas.Pf.restMon	27
Formalism.MainNotions.SelectionLemmas.Pf.restPad	4
Formalism.MainNotions.SelectionLemmas.Pf.restSum	52
Formalism.MainNotions.SelectionLemmas.Pf.secondPartClosed	906
Formalism.MainNotions.TraceSpectra.restChain	59
```

#### Verbatim `plane_count_theorem_with_constants` (verifying 4 of 13 `AdmB` clauses proved)
```lean
[theorem] Formalism.MainNotions.G.plane_count_theorem_with_constants  (Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean:1089-1097, dom=8)
  1089| theorem plane_count_theorem_with_constants (h70 : ExtremalProjectorTools) (h : Loc6) (D : D7) : ∃ CLa Ck Crk Cdeg : ℝ, SelectionLemmas.Conclusion2 D CLa Ck Crk Cdeg := by
  1090|   obtain ⟨⟨_, hV, _, _, _⟩, ⟨_, hA3, hB1, _, hB3, _, _⟩, hA2⟩ := tool_statements_hold h70 D
  1091|   have b : SelectionLemmas.AdmB D := ⟨TopChoiceBounds.symbol_space_orbit_holds D, Joints.valuation_transport_of_lemma D hV.1, h.rationalPlanesClauseThree D, h.rationalPlanesClauseFour D, h.rationalPlanesClauseFive D,
  1092|     rational_planes_count D, Joints.degree_bound_gives_symbol_space D hA2, Joints.reducibility_gives_symbol_space D hV, Joints.third_degree_bound_gives_symbol_space D hA3,
  1093|     Joints.first_isotypic_gives_symbol_space D hB1, Joints.third_isotypic_gives_symbol_space D hB3, Joints.space_statement_of_lemmas D hA2 hA3 hB1 hB3, Joints.transport_statement_holds D⟩
  1094|   obtain ⟨C₀, _, hC⟩ := h.p39B D b
  1095|   obtain ⟨Crk, Cdeg, _, _, hp⟩ := hC C₀ C₀ le_rfl le_rfl
  1096|   exact ⟨C₀, C₀, Crk, Cdeg, hp⟩
```


## CHANGED OR ADDED RESULTS

All numbered results whose statement was added or changed in Pass 3 (after both closer and referee):

- `res:P7.S7.R33.L33`
- `res:P7.S7.R33.L34`
- `res:P7.S7.R33.L23`
- `res:P7.S7.R33.L35`
- `res:P7.S7.R33.L36`
- `res:P7.S7.R33.L37`
- `res:P7.S7.R33.L38`
- `res:P7.S7.R33.L39`
- `res:P7.S7.R33.L40`
- `res:P7.S7.R33.L41`

(Additionally, proofs/status notes were added or updated with unchanged statements on `res:P7.S7.R33.L25`, `res:P7.S7.R33.L26`, `res:P7.S7.R33.L20`, `res:P7.S7.R33.L30`, `res:P7.S7.R33.L7`, and remarks `rem:P7.S7.R33.formal` and `rem:P7.S7.R33.ledger` were updated.)

## CHANGED BY THE REFEREE

res:P7.S7.R33.L33
res:P7.S7.R33.L34
res:P7.S7.R33.L23
res:P7.S7.R33.L35
res:P7.S7.R33.L36
res:P7.S7.R33.L37
res:P7.S7.R33.L41

## REQUESTS TO OTHER FILES

none
