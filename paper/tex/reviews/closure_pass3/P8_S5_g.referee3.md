# Pass 3 Referee Report: `P8_S5_g`

Section file: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.tex` (unit `P8.S5.R18`, "Loop rows").
Blind unfolding notes written before reading `P8_S5_g.tex`, `P8_S5_g.closure.md`, or `P8_S5_g.evidence.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S5_g/blind_lean_notes.md`.
Mechanical diff integrity vs `before_pass3/P8_S5_g.tex`: 0 deleted labels, 11 added result labels (`L14`--`L24`), `\Origin` count 15 -> 26, `\Lean` count 15 -> 26, Ledger remarks 1 -> 1 (`res:P8.S5.R18.ledger`).
Post-repair build `P8_S5_g_g`: OK, 53 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 non-ASCII bytes, 0 missing `\cref` targets, 0 missing `\LeanRef` names (258 checked).

---

## STATEMENT AUDIT

All 14 numbered results added or reported in Pass 3 were audited clause-by-clause against the blind Lean unfolding BEFORE referee repair. Summary: **14 audited — 8 EXACT, 1 DEVIATION, 5 WRONG, 0 NOT CHECKED**. All 6 non-EXACT statements were repaired in place in `P8_S5_g.tex`.

| Label | First Lean root | Verdict (pre-repair) | Repair applied |
|---|---|---|---|
| `res:P8.S5.R18.L14` | `ReciprocityTheory.ChartRestriction.DS.DecInf.decSm` | **EXACT** | none |
| `res:P8.S5.R18.L15` | `GlobalTheory.T.rows_raw_mass_and_genus_mass` | **EXACT** | none |
| `res:P8.S5.R18.L16` | `GlobalTheory.CritLevelGap.along_family` | **EXACT** | none |
| `res:P8.S5.R18.L17` | `GlobalTheory.GramHeight.height_bounds` | **WRONG** | repaired in place (added `FrameOK`, defined $\varrho_l$ and $\abs{D_l}_\tau$ in statement & preamble) |
| `res:P8.S5.R18.L18` | `Formalism.MainNotions.LatticeGluingRadicals.lattice_lemma_one` | **WRONG** | repaired in place (resolved $L_0$ clash via $L_0^{\mathrm{sub}}$, added $c_a\in E^\times$) |
| `res:P8.S5.R18.L19` | `Formalism.MainNotions.LatticeGluingRadicals.theorem_A_section` | **WRONG** | repaired in place (defined $\Theta_{\mathrm{pairs}}$, $\Theta$, $\Theta''$ and $\iota$-compatibility) |
| `res:P8.S5.R18.L20` | `Formalism.MainNotions.LatticeGluingRadicals.theorem_B_section` | **WRONG** | repaired in place (defined "generic modulo $g$" in (a) and $\nu_\tau(t_0)$ in (b)) |
| `res:P8.S5.R18.L6` | `GlobalTheory.T.loopRowBounds_along_family_largeGaps` | **EXACT** | none |
| `res:P8.S5.R18.L7` | `GlobalTheory.T.stabiliserCovolume_relevantTerm_le_heightPow` | **EXACT** | none |
| `res:P8.S5.R18.L21` | `beta_l_unique` | **EXACT** | none |
| `res:P8.S5.R18.L22` | `GlobalTheory.Sloc.CoefWeighted.coefWeightedLoc_uncond` | **EXACT** | none |
| `res:P8.S5.R18.L23` | `GlobalTheory.RMeasAll.rMeasEx_all` | **DEVIATION** | repaired in place (unpacked `RMeas`/`IsRootMeasR` explicitly) |
| `res:P8.S5.R18.L24` | `Formalism.L2.SG.LoopsTies.tiesR` | **WRONG** | repaired in place (fixed `(G2)` -> `(G4)` decay, removed spurious `res:P5.S3.R03`, fixed $C_1$) |
| `res:P8.S5.R18` | `Formalism.L2.SG.ThmSOwn.LoopRowS` / `GlobalTheory.LoopRowsCloseGap.loop_rows_closed_gap` | **EXACT** | none |

### Detailed evidence for every DEVIATION and WRONG statement

#### 1. `res:P8.S5.R18.L17` — **WRONG** [blocker]
- **Issues in Pass 3 text:**
  1. Missing hypothesis `FrameOK D Λ F'` (`IsFixedConv Λ (gS D) F' ∧ XLam Λ F' = XS D F'.fl`): `stHH` requires `IsTermF D Λ (lf D F0) F'` = `IsTerm ∧ FrameOK`, and `zhat_integral` requires `XLam Λ F' = XS D F'.fl` to ensure frame vectors of $F'$ lie in $\Lambda$. The printed text said only "let $F'$ be a term flag for $(\Lambda, F_0)$ of level $\Tu{u'}$" without stating `FrameOK`.
  2. Undefined normalisation factors $\varrho_l$ and $|D_l(Z_0)|_\tau$: the printed statement wrote "(with the coordinate normalisation factors $\varrho_l>0$)" without defining $\varrho_l = \rd_E^{-(r_S+1-l)}$ and left the $\rd_E$-normalisation of $|D_l(Z_0)|_\tau$ undefined — contradicting preamble line 44, which defined $|D_l(Z)|_\tau$ as simply "the absolute value at $\tau$". It also used $\hat Z^{\pm}$ before its definition in `L12`.
- **Verbatim Lean evidence (`rhq.py`):**
```lean
[def] Formalism.MainNotions.S.UnitaryVolumeMass.stHH  (Formalism/SharpRestriction/CuspSpanNormBounds/CongruenceAtSplitFrobeniusHolds.lean:588-600, dom=1)
   588| def stHH (large₂ : SizeData₂ D) (u u' : D.what₂.Word) (C' Cl Cg cb Cu cT CT C0 A C : ℝ) : Prop :=
   589|   Hyp D large₂ u u' C' Cl Cg cb Cu cT CT C0 A →
   590|   ∀ F0 : FlagG (VS D) D.R.rS ((Tu D u : ℕ) : D.host.E), F0.e = D.sp.hypE → F0.z = D.zmOf u →
   591|   ∀ Λ : LatV D, IsRowLat D F0 Λ →
   592|   ∀ F' : FlagU D u', IsTermF D Λ (lf D F0) F' → RelZ D (ZhatL (lf D F0) F') →
   593|     NT D u ≤ HHZ D large₂.sc.b C (ZhatL (lf D F0) F') ∧
   594|     ∏ τ, max 1 (Gz D (Tu D u) (Tu D u') (ZhatL (lf D F0) F') τ) ≤ HHZ D large₂.sc.b C (ZhatL (lf D F0) F') ∧
   595|     ∏ τ, max 1 (Gz D (Tu D u) (Tu D u') (ZhatL (lf D F0) F') τ)⁻¹ ≤ HHZ D large₂.sc.b C (ZhatL (lf D F0) F') ∧
   596|     ∃ Z : GramM D, ZEquiv (ZhatL (lf D F0) F') Z ∧
   597|       ∀ (j : ℕ) (I J : Fin j ↪o Fin (D.R.rS + 1)), (Z.submatrix I J).det ≠ 0 →
   598|         ∏ τ, max 1 (absMinor D Z I J τ) ≤ HHZ D large₂.sc.b C (ZhatL (lf D F0) F') ∧
   599|         ∏ τ, max 1 (absMinor D Z I J τ)⁻¹ ≤ HHZ D large₂.sc.b C (ZhatL (lf D F0) F')

[def] Formalism.MainNotions.S.FrameOK  (Formalism/SharpRestriction/CuspSpanNormBounds/FlagEEqHyperbolic.lean:119-121, dom=1)
   119| def FrameOK {T' : D.host.E} (Λ : Submodule (𝓞 D.host.E) (VS D).V) (F' : LFlag (VS D) D.R.rS T') : Prop :=
   120|   IsFixedConv Λ (gS D) F' ∧ XLam Λ F' = XS D F'.fl

[def] Formalism.MainNotions.S.XS  (Formalism/SharpRestriction/CuspSpanNormBounds/FlagEEqHyperbolic.lean:93-98, dom=1)
    93| def XS {T : D.host.E} (F0 : FlagG (VS D) D.R.rS T) : Submodule (𝓞 D.host.E) (VS D).V :=
    94|   Submodule.span (𝓞 D.host.E)
    95|     {y | ∃ (a : Fin D.R.rS) (x : D.host.E),
    96|       x ∈ (ddS D ^ (-((D.R.rS : ℤ) - (a : ℕ))) : FractionalIdeal (nonZeroDivisors (𝓞 D.host.E)) D.host.E) ∧
    97|         y = x • F0.e a}
```
- **Repair:** Updated preamble "Sizes of Gram matrices" to define $\varrho_l = \rd_E^{-(r_S+1-l)}$, $|D_l(Z)|_\tau = |\tau(D_l^{\mathrm{raw}}(Z))|\,\rd_E^{-2\sum_{a=1}^l(r_S+1-a)}$, and $\hat Z^{\pm}(F_0,F')$; added the explicit `FrameOK` hypothesis and explicit definitions of $\varrho_l$ and $|D_l(Z_0)|_\tau$ to `L17`.

#### 2. `res:P8.S5.R18.L18` — **WRONG** [blocker]
- **Issues in Pass 3 text:**
  1. Symbol clash and undefined object: defined $\Lambda_a$ using $x \in H' \cap L_0(\Lambda, F) \cap L_0(\Lambda, F')$, whereas $L_0(\Lambda, F_0)$ was defined in `L15` (line 303) as the lattice `L0X` inside the $k$-dimensional base space $W_0$, while here Lean uses `L0sub Λ F = Lsub Λ F ∩ ker(h(z, ·))` inside the ambient space $V$, which was never defined.
  2. Minor omission: fixed-flag hypothesis wrote "scalars $c_a e_a$" without specifying $c_a \in E^\times$.
- **Verbatim Lean evidence (`rhq.py`):**
```lean
    90| def Lsub {T : E} (F : LFlag S r T) : Submodule (𝓞 E) S.V :=
    91|   (Lrep Λ F ⊔ toO S (Xsp F)) ⊓ toO S (orth S (Xsp F))
    92| 
    93| def L0sub {T : E} (F : LFlag S r T) : Submodule (𝓞 E) S.V :=
    94|   Lsub Λ F ⊓ toO S (LinearMap.ker (S.hT F.fl.z))
...
   181| def La (g : ℕ) (F : LFlag S r T) (F' : LFlag S r T') : Submodule (𝓞 E) S.V :=
   182|   Submodule.span (𝓞 E)
   183|     {x | x ∈ Hp Λ F F' ∧ x ∈ L0sub Λ F ∧ x ∈ L0sub Λ F' ∧ IotaRel Λ g F F' x}
```
- **Repair:** Explicitly defined $L_0^{\mathrm{sub}}(\Lambda, F) = L_{\mathrm{sub}}(\Lambda, F) \cap z^\perp$ and $L_0^{\mathrm{sub}}(\Lambda, F') = L_{\mathrm{sub}}(\Lambda, F') \cap (z')^\perp$, defined $\Lambda_a$ as the $\cO_E$-span using $L_0^{\mathrm{sub}}$, and specified $c_a \in E^\times$.

#### 3. `res:P8.S5.R18.L19` — **WRONG** [blocker]
- **Issues in Pass 3 text:**
  1. The subspaces $\Theta \subseteq H'$ and $\Theta'' \subseteq H''$ are NEVER defined anywhere in `P8_S5_g.tex`, leaving $s = k - \dim_E\Theta$, $M_{\mathrm{lat}} = \Lambda_a \cap \Theta$, "non-degenerate modulo $(\Theta, \Theta'')$", and $\dim_E\mathrm{rad}_L = \dim_E\Theta + 1$ undefined.
  2. $\iota$-compatibility (`IotaCompat`) was left opaque ("compatible with the $\iota$-relation modulo $g$").
- **Verbatim Lean evidence (`rhq.py`):**
```lean
   206| def IotaCompat (g : ℕ) : Prop :=
   207|   ∀ x' ∈ Lrep Λ F', ∀ l ∈ Lrep Λ F, (l - x' ∈ NgX Λ g F F' ↔ l - β x' ∈ NgX Λ g F F'')
...
   213| def ThPairs : Submodule E (S.V × S.V) :=
   214|   ((Hp Λ F F').prod (Hp Λ F F'')) ⊓
   215|     (Xsp F).comap (LinearMap.fst E S.V S.V - LinearMap.snd E S.V S.V) ⊓
   216|     (Xsp F'').comap ((β : S.V →ₗ[E] S.V) ∘ₗ LinearMap.fst E S.V S.V - LinearMap.snd E S.V S.V)
   217| 
   218| def Th : Submodule E S.V := (ThPairs Λ F F' F'' β).map (LinearMap.fst E S.V S.V)
   219| 
   220| def Th'' : Submodule E S.V := (ThPairs Λ F F' F'' β).map (LinearMap.snd E S.V S.V)
```
- **Repair:** Explicitly defined $\Theta_{\mathrm{pairs}}$, $\Theta$, $\Theta''$ and unpacked $\iota$-compatibility modulo $g$ in the statement of `L19`.

#### 4. `res:P8.S5.R18.L20` — **WRONG** [blocker]
- **Issues in Pass 3 text:**
  1. In part (b), the quantity $\nu_\tau(t_0)$ appearing in the displayed bound $\prod_{\tau\in\Pl}\min(\nu_\tau(t_0), \Tu{u'}) \le (4\sqrt{\Tu{u'}/\Tu u}\,g)^f$ is completely undefined in the statement and everywhere prior in the section.
  2. In part (a), the hypothesis "generic modulo $g$" (`IsGeneric`) is never defined anywhere in `P8_S5_g.tex`.
- **Verbatim Lean evidence (`rhq.py`):**
```lean
   259| def Mplus {T T' : E} (g : ℕ) (F : LFlag S r T) (F' : LFlag S r T')
   260|     (ξ : Matrix (Fin (r + 1)) (Fin (r + 1)) (𝓞 E)) : Submodule (𝓞 E) S.V :=
   261|   Submodule.span (𝓞 E)
   262|     ((XLam Λ F : Set S.V) ∪ {F.zt} ∪
   263|       Set.range fun b => ((g : E)⁻¹) • (frame F' b - frameAct (frame F) ξ b))
   264| 
   265| def IsGeneric {T T' : E} (g : ℕ) (F : LFlag S r T) (F' : LFlag S r T') : Prop :=
   266|   ∃ ξ, AdmWit Λ g F F' ξ ∧ ∀ P : HeightOneSpectrum (𝓞 E),
   267|     (((g : 𝓞 E) ∈ P.asIdeal) → (haveI := P.isPrime; Formalism.HermitianLatticesTheory.localization₂ P.asIdeal (BLat Λ F F') =
   268|       Formalism.HermitianLatticesTheory.localization₂ P.asIdeal (Mplus Λ g F F' ξ))) ∧
   269|     (((g : 𝓞 E) ∉ P.asIdeal) → (haveI := P.isPrime; Formalism.HermitianLatticesTheory.localization₂ P.asIdeal (BLat Λ F F') =
   270|       Formalism.HermitianLatticesTheory.localization₂ P.asIdeal (UU Λ F F')))
```
- **Repair:** Unpacked "generic modulo $g$" (`IsGeneric` / `Mplus`) in (a) and explicitly defined $\nu_\tau(t_0) = G_\tau(Z_{t_0})/(\Tu u\,\abs{D_{r_S}(Z_{t_0})}_\tau^2) = \Tu{u'}\mathrm{sh}_\tau(F_{t_0}, F'_{t_0})^2$ in (b).

#### 5. `res:P8.S5.R18.L23` — **DEVIATION** [major]
- **Issue in Pass 3 text:** The conclusion asserts that $\nu$ satisfies "the relative-measure condition for $(W_\tau, \gamma_{t,\tau})$ with parameter $\theta=1$" (`RMeas`), a predicate that is never defined anywhere in the paper.
- **Verbatim Lean evidence (`rhq.py`):**
```lean
   153| def IsRootMeasR (z z' : Fin (2 * D.R.rS + D.R.k + 1) → ℂ) (p : Point ℂ (D.R.rS + 1)) (γ : MatKR D.R.k D.R.rS)
   154|     (μR : Measure (Mt D.R.k D.R.rS)) : Prop :=
   155|   ∃ n ∈ Nset D.R.k D.R.rS, ∃ n' ∈ Nset D.R.k D.R.rS, ∃ g₀ : MatKR D.R.k D.R.rS,
   156|     γ = n * g₀ * n' ∧ ZhatO D.R.k D.R.rS z z' g₀ = ptMat p ∧
   157|     ∃ μ₀ : Measure (Mt D.R.k D.R.rS),
   158|       μ₀ {x | Matrix.of x ∉ Rset D.R.k D.R.rS g₀} = 0 ∧
   159|       μ₀.map (rootCoords D.R.k D.R.rS z' p) =
   160|         ENNReal.ofReal ((2 * D.host.ka / gg D / (2 * Real.pi)) ^ (rootPat p).card) • volume ∧
   161|       μR = μ₀.map (fun x => fun i j => (n'⁻¹ * Matrix.of x * n') i j)
   162| 
   163| def RMeas (W : LocW D.R.k D.R.rS) (γ : MatKR D.R.k D.R.rS) (θ' : ℝ) (νR : Measure (Mt D.R.k D.R.rS)) :
   164|     Prop :=
   165|   ∃ (p : Point ℂ (D.R.rS + 1)) (μR : Measure (Mt D.R.k D.R.rS)), IsRootMeasR D W.z W.z' p γ μR ∧
   166|     IsQuotMeas W.μG (ENNReal.ofReal θ' • μR) νR
```
- **Repair:** Explicitly unpacked `RMeas` and `IsRootMeasR` (with the root-coordinate scaling factor $(\kappa/(\pi g))^{\abs{\mathrm{roots}(p)}}$) in the statement and aligned the proof's notation.

#### 6. `res:P8.S5.R18.L24` — **WRONG** [blocker]
- **Issues in Pass 3 text:**
  1. Part (b) (and Step 3 of the proof) misidentified the lowest-$K$-type matrix-coefficient decay input (`DecLow`, which is the first field `hH.1.1.1` of `BranchingSupport.HypsG`, i.e., component **(G4)**) as **"the lowest-$K$-type decay (G2)"**, whereas **(G2)** in line 24 is multiplicity one of the lowest $K$-type (`LowKMultOneG`)!
  2. Part (b) (and Step 3 of the proof) falsely claimed that the binary unramified hermitian representation theorem (`res:P5.S3.R03`, `GlobalTheory.hermRepUnram`) supplies $y_F$ and $(B, M)$. In Lean, neither `hyFG`, `BGW`, `MGW`, nor `tiesR` depends on `HermRepUnram`; `loop_rows_closed_gap` introduces `Fact HermRepUnram` solely to instantiate `Formalism.HermitianLattices.Ext.L3.siegelMassRatio` (`res:P5.S3.R08`) for `L6` and `L5`.
  3. Minor in (a): wrote "any constant function $C_1$ on $\cls$" for `C1f : List ℝ → ℝ` evaluated at `Fm.cOut`.
- **Verbatim Lean evidence (`rhq.py` / `rhx.py`):**
```lean
[def] GlobalTheory.GapIn.Hyp  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/UniqGapOfUniq.lean:34-36, dom=1)
    34| def Hyp : Prop :=
    35|   BranchingSupport.HypsG ∧ UniqGap ∧ Formalism.MainNotions.DiscreteSeriesWeylDimension.LowKMultOneG ∧ Formalism.L2.SG.Pf.SzHypFD.DsigHC

-- LoopRowsOfLargeGapDiscreteSeries.lean lines 72-80 & 126-135:
    72| variable [Fact Formalism.L2.SG.SplitPrimeNormLemmas.CoefWeightedLoc] [Fact Formalism.FourierDecayAlt.ThreeDimData.DecLow] in
    73| 
    74| def BGW (hBW : Formalism.L2.SG.LocWSOf.BesselOfW) (C1f : List ℝ → ℝ) (hC1 : ∀ l, 0 ≤ C1f l) :
...
   127|   haveI : Fact Formalism.HermitianLattices.Ext.L3.HermRepUnram := ⟨GlobalTheory.hermRepUnram⟩
   128|   haveI : Fact Formalism.L2.SG.SplitPrimeNormLemmas.CoefWeightedLoc := ⟨GlobalTheory.Sloc.CoefWeighted.coefWeightedLoc_uncond⟩
   129|   haveI : Fact Formalism.FourierDecayAlt.ThreeDimData.DecLow := ⟨hH.1.1.1⟩
   130|   haveI : Fact Formalism.FourierDecayAlt.ThreeDimData.DecInf := ⟨hH.1.1.2.1⟩
...
   135|   choose C₀F thrF hR using GlobalTheory.T.loopRowBounds_along_family_largeGaps Formalism.HermitianLattices.Ext.L3.siegelMassRatio hH hBp

[theorem] Formalism.HermitianLattices.Ext.L3.siegelMassRatio  (Formalism/GL3MeanSquares/GenusMeanAsymptotics/UnimodularClassRepresentatives/SiegelMassRatioOfLI.lean:59-60, dom=1)
    59| theorem siegelMassRatio : Formalism.HermitianLatticesTheory.SiegelMassRatio := siegelMassRatio_of_LI hermRepUnram liStat
```
- **Repair:** Replaced `(G2)` with lowest-$K$-type matrix-coefficient decay (from `(G4)`), removed `res:P5.S3.R03` from `L24`(b)/Step 3 (moving it to `R18` Step 4 where `siegelMassRatio` actually uses it), and clarified $C_1(\Fam) = C_{1f}(c_{out}(\Fam))$ in `L24`(a).

---

## PROOF REVIEW

Proof bodies of all Pass 3 added/rewritten results (`L14`--`L24`, `L6`, `L7`, `R18`, paragraph "The gap input") were checked against the Lean proof scripts, along with all 258 `\LeanRef`s (0 missing) and all external `\cref`s (0 missing).

Findings BEFORE referee repair (excluding the 5 statement blockers and 1 statement major already listed above): **2 proof blockers, 5 proof/ledger majors, 5 minors** — total across statements + proofs + ledger: **7 blockers, 6 majors, 5 minors**. ALL were repaired in place in `P8_S5_g.tex`.

### Proof Blockers (2)

1. **`res:P8.S5.R18.L16` proof of (iii) [blocker]:**
   - The closer cited `\cref{res:P14.S4.W20.L3}`, whose hypothesis $C_w\log b \le m-1$ does NOT hold in `L16` (where $C_u \in \R$ is arbitrary); mixed an erroneous $1/k$ denominator factor with `(with c_1 \ge 1/8)`; and asserted `$B \ge k^3$ from the scale data`, which is neither the source nor strong enough to yield $k^{3r_S}$.
   - **Verbatim Lean evidence (`GlobalTheory.CritLevel.tcrit_low`, `IsWordLetters.lean:335-359, 385-389, 441-446`):**
```lean
   335| theorem num_bound (k m r : ℕ) (B P ae c ka : ℝ) (hm : m = 2 * r + 2) (h40 : 40 ≤ m) (hk : 5 ≤ k)
   336|     (hB : (k : ℝ) ^ 40 ≤ B) (hP : B ^ m ≤ P) (ha0 : 0 < ae) (ha : ae ≤ B ^ 4) (hc : 1 / 8 ≤ c) (hka0 : 0 < ka)
   337|     (hka : ka ≤ 4) : (k : ℝ) ^ (3 * r) ≤ c * (ka ^ (m - 1))⁻¹ * P / ae := by
...
   385|   set B := bOne D τ 1 with hBdef
   386|   have hB : (D.R.k : ℝ) ^ 40 ≤ B := by
...
   441|   have hlow := Final.sz_tcritLower c D.R.rS large₂.sc.b (letters D u) D.host.ka D.host.rdE (gg D) (VV D τ) hOk hm hSm
```
   - **Repair:** Rewrote proof of (iii) using Step 5 of `\cref{res:P8.S5.R07.L5}` (`Formalism.FourierDecayAlt.Final.sz_tcritLower`), $B = \beta_1^{\mathrm{HC}}(\tau) \ge k^{40}$, $m \ge 40$, $c_1(\tau) \ge 1/8$, $a^{\mathrm{eff}} \le B^4$ (both non-top and top places), $\kappa \le 4$, and `num_bound`.

2. **`res:P8.S5.R18.L17` proof Step 2 [blocker]:**
   - The closer claimed "the product over $\tau\in\Pl$ of the normalised minors of any non-zero minor of $Z$ (and of $G_\tau(Z_0)$) is at least $1$, because the corresponding ideal norms are positive integers." This is **mathematically false**: for $Z_{11} = 1$, $\prod_\tau |\mu_{1,1}(Z)|_\tau = \rd_E^{-2r_S f} < 1$.
   - **Verbatim Lean evidence (`GlobalTheory.GramHeight.minors_le`, `EquivIntegral.lean:321-365`):**
```lean
   330|   have hint : ∀ l, IsIntegral ℤ (leadMinorE Z l) := fun l => lead_integral D Z h l
   331|   have hZ2 : ∀ a b, IsIntegral ℤ (Z₂ a b) := equiv_integral D h he
   332|   have hμ : IsIntegral ℤ (Z₂.submatrix I J).det := by
...
   358|   have hR0 : 0 < (∏ a, (rhoF D (I a) * rhoF D (J a))) := Finset.prod_pos (fun a _ => mul_pos (rho_bounds D _).1 (rho_bounds D _).1)
   359|   have hR1 : (∏ a, (rhoF D (I a) * rhoF D (J a))) ≤ 1 := by
...
   365|   have hRinv : (∏ a, (rhoF D (I a) * rhoF D (J a)))⁻¹ ≤ Y := by
```
   - **Repair:** Rewrote Step 2 faithfully to `EquivIntegral.lean`: `zhat_integral` gives integrality of the **raw** entries and minors; `PP_inv_le` applies to those raw algebraic integers; setting $Y = b^{m^2} \ge \rd_E^{2(r_S+1)^2}$ strips off the $\rd_E$-normalisation factors at cost $Y^f$ (resp. $Y^{2f}$ for $G_\tau^{-1}$), and `QQ_le` + `final_le` convert $W^f\mathrm{QQ}(Z_0)^2$ into $\mathcal H_C(Z_0)$.

### Proof & Ledger Majors (5)

1. **`res:P8.S5.R18.L15` proof Step 3 [major]:**
   - Wrote "$\varepsilon\bar\varepsilon \in T\cO_E$. Putting $w = y + (\varepsilon/T)x \in W_0$ gives $h_0(w,w) - T^{-1} \in \cO_E$." Expanding $h_0(w,w)$ produces $T^{-2}\varepsilon\bar\varepsilon\,h_0(x,x)$, which requires $\varepsilon\bar\varepsilon \in T^2\cO_E$.
   - **Verbatim Lean evidence (`GlobalTheory.Mass.RowEx.exists_idem`, `ExistsUnimodularGe.lean:87-89`):**
```lean
    87| theorem exists_idem (P : Ideal (𝓞 K)) (T : 𝓞 K) (hc : IsCoprime P (conjIdeal (K := K) P))
    88|     (hP : P * conjIdeal (K := K) P = Ideal.span {T}) :
    89|     ∃ ε m n : 𝓞 K, (ε : K) + star (ε : K) = 1 + m * T ∧ (ε : K) * star (ε : K) = n * T ^ 2 := by
```
   - **Repair:** Fixed to $\varepsilon = a^2$ giving $\varepsilon+\bar\varepsilon \equiv 1 \pmod{T\cO_E}$ and $\varepsilon\bar\varepsilon = (a\bar a)^2 \in T^2\cO_E$ (`GlobalTheory.Mass.RowEx.exists_idem`).

2. **`res:P8.S5.R18.L6` proof Step 0 & Step 4 [major]:**
   - Unfolding-free copying of the misleading Lean name `ArchimedeanSignatureMatching` (= `UnitaryVolumeMass.stSW`, the corank-one generic-flag mean count / switch bound of `GlobalTheory.LoopC.GenericMean.main`) led Step 0 to call $c_S$ "archimedean signature matching" and Step 4 to falsely attribute `small_term_amplitude_le` to "local decay and signature matching (Ledger items (1)--(2))", whereas `small_term_amplitude_le` does not use `stSW` (Ledger item (1)) at all.
   - **Verbatim Lean evidence (`AmplitudeAndVolumeBounds.lean:123-124` & `RowsOneC.lean:197-204`):**
```lean
   123| def ArchimedeanSignatureMatching (large₂ : SizeData₂ D) (u u' : D.what₂.Word) (C' Cl Cg cb Cu cT CT C0 A C : ℝ) : Prop :=
   124|   UnitaryVolumeMass.stSW D large₂ u u' C' Cl Cg cb Cu cT CT C0 A C
...
   197| theorem small_term_amplitude_le (h : rows_Hyps Y C' Cl Cg cb Cu cT CT C0 A c Cpr Ca C2 Ch δ δm q)
   198|     (h7 : VanishingOnXAndXPlus.adm7 D large₂ C' Cl Cg cb Cu cT CT C0) (hδ2 : δ ≤ 1 / 2) (hδm0 : 0 ≤ δm) (hδm : δm ≤ 1 / 4) (hCa : 0 ≤ Ca)
   199|     (hCak : (max Ca 1) ^ 3 ≤ D.R.k) (t : D.s.Term u u') (hG : D.s.Gterm t ≠ 0) (hrel : D.s.relevant t) (hsm : IsSmallTerm Y t) :
```
   - **Repair:** Replaced "archimedean signature matching" with "corank-one generic-flag mean count (switch bound, constant $c_S$)" in Step 0, and corrected Step 4 to cite Ledger item (2), `L16`, and `L17`.

3. **`res:P8.S5.R18.L21` proof Step 5 [major]:**
   - Wrote "one finds $t_1 \in \cO_E \setminus \mathfrak P$ and $\ell_0 \in \Lambda$ with $\ell_0 - t_1 y \in g\Lambda$ (`EigB.iotaLift`)", omitting the essential condition $\ell_0 \in X(F)^\perp$ (`Lrep Λ F`), without which `IotaCompat` cannot be applied to $(t_1 y, \ell_0)$ in the next sentence.
   - **Repair:** Corrected to $\ell_0 \in \Lambda \cap X(F)^\perp$.

4. **`res:P8.S5.R18.L24` proof Step 2(i) & Step 3 [major]:**
   - Step 2(i) claimed $\prod_\tau G_z(Z_t,\tau)$ and $\prod_\tau |D_l(Z_t)|_\tau^2$ equal the norm of a non-zero algebraic integer in $\cO_E$; in fact $\mathfrak d = \mathfrak d_{\Ep/\Q}\cO_E$ need not be principal, and Lean (`LoopsTies.lean:165-279`) uses $G(F_t,F'_t) \in \mathfrak d^{2r_S(r_S+1)}$ and $D_l^{\mathrm{raw}}(Z_t) \in \mathfrak d^{l(2r_S+1-l)}$ with $N(\mathfrak d) = \rd_E^{2f}$, giving the square root of the $\cO_E$-ideal norm (resp. ideal norm) of a non-zero integral ideal. Step 3 repeated the wrong `(G2)` and `res:P5.S3.R03` attributions.
   - **Verbatim Lean evidence (`LoopsTies.lean:179-181, 256-259`):**
```lean
   179| theorem gval_mem (T : TermTie D) {u u' : D.what₂.Word} (t : D.s.Term u u')
   180|     (hX : XLam (T.abelian₂ t) (T.fl t) = XS D (T.fl t).fl) (hX' : XLam (T.abelian₂ t) (T.fl' t) = XS D (T.fl' t).fl) :
   181|     ∃ o ∈ dI D ^ (2 * (D.R.rS * (D.R.rS + 1))), (o : D.host.E) = Gval (T.fl t) (T.fl' t) := by
...
   257|     obtain ⟨o, ho, eo⟩ := leadMinor_mem T t (hX t).1 (hX t).2 l hl
   258|     have hD0 : (o : D.host.E) ≠ 0 := by rw [eo]; exact hD
   259|     have hsq := prod_sq_ge (l * (2 * D.R.rS + 1 - l)) o ho hD0
```
   - **Repair:** Corrected Step 2(i) to the exact ideal-norm proof and repaired Step 3.

5. **`res:P8.S5.R18.ledger` item (1) [major]:**
   - Misdescribed `HerrCocycleExtensionClass` (= `stHH`, already proved in `L17`) and `ArchimedeanSignatureMatching` (= `stSW`, switch bound / generic-flag mean count) as "extension classes, signature matching".
   - **Repair:** Replaced with `(mean flag-pair count, corank-one generic-flag mean count / switch bound, and partner count)`.

### Minors Repaired (5)
1. `res:P8.S5.R18.L15` proof Step 2: replaced citation to `res:P8.S6.R05.L11`~(a) (which assumes `KH` and `(T1)`) with a direct one-sentence justification from unimodularity of $\Lambda$ and primitivity of $z_u$.
2. `res:P8.S5.R18.L16` proof (iv): replaced vague "congruent to a residue prime to $g$ and $>2$" with $\Tu u \equiv 1 \pmod{g^2}$, $g = g_0g_1 \ge 4$.
3. `res:P8.S5.R18.L24` proof Step 1(iii) & 2(iii): added citation `\cref{res:P8.S5.R11.L11}~(i)` for `atSomeAll_holds` and sharpened Step 2(iii) from "fixed fractional ideal" to $\mathfrak d^{(r_S-a)+(r_S-b)}$ scaled by $\varrho_{a+1}\varrho_{b+1}$.
4. `res:P8.S5.R18` proof Step 2 & Step 4: removed `res:P5.S3.R03` from Step 2 (`L24`~(b)), noted `(G4)` decay there, and placed `res:P5.S3.R03` (`GlobalTheory.hermRepUnram`) in Step 4 where `siegelMassRatio` actually uses it.
5. `res:P8.S5.R18.ledger` item (2): expanded abbreviated Lean names to full namespaces and noted Step 4 alongside Step 2~(i) and Step 3.

### Clean proofs verified verbatim against Lean
- `res:P8.S5.R18.L14` (4 steps match `DecInf.lean` and `DecS` verbatim).
- `res:P8.S5.R18.L18` (parts (a) and (b) match `LatticeGluingRadicals.lean` verbatim once `L0sub` is defined).
- `res:P8.S5.R18.L19` (Steps 1--4 including `j_main_abs`, `k_arch`, `k_oneside` verified exact).
- `res:P8.S5.R18.L20` (Steps 1--3 and part (b) verified exact).
- `res:P8.S5.R18.L22` (gap constants and Cartan integrability verified exact).
- `res:P8.S5.R18.L23` (root Haar and Weil quotient construction verified exact).
- `res:P8.S5.R18.L7` (only parenthetical cross-reference updated in Pass 3; proof clean).
- Unnumbered paragraph "The gap input" (all Appendix A and `L14` citations verified exact).

---

## LEDGER REMARKS

- Remaining Ledger remarks after repair: **1** (`res:P8.S5.R18.ledger`), containing **2** genuinely open large-cone items:
  1. `GlobalTheory.T.rowCounts_uniform_constants_families` (mean flag-pair count, corank-one generic-flag mean count / switch bound, and partner count beyond `L17`; transitive cone $\approx 5{,}250$ declarations).
  2. `GlobalTheory.T.amplitude_bounds_uniform_large_gap_families` (uniform amplitude bounds: loss products, decay, Schur bounds; dominated subtree 53, transitive cone $\approx 25{,}379$ declarations).
- All 5 resolved Pass 2 items (`(1)` via `L15`--`L16`, `(4)` via `L18`--`L19`, `(5)` via `L20`, `(6)` via `L21`--`L24`, `(7)` via `L14`) and the `stHH` half of `(2)` (via `L17`) are now genuinely proved on the page after our repairs, with zero disguised outlines and zero dangling Ledger references.

---

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R18.L14` (added in Pass 3)
- `res:P8.S5.R18.L15` (added in Pass 3; proof repaired by referee)
- `res:P8.S5.R18.L16` (added in Pass 3; proof repaired by referee)
- `res:P8.S5.R18.L17` (added in Pass 3; statement and proof repaired by referee)
- `res:P8.S5.R18.L18` (added in Pass 3; statement repaired by referee)
- `res:P8.S5.R18.L19` (added in Pass 3; statement repaired by referee)
- `res:P8.S5.R18.L20` (added in Pass 3; statement repaired by referee)
- `res:P8.S5.R18.L6` (proof changed in Pass 3; proof repaired by referee)
- `res:P8.S5.R18.L7` (parenthetical cross-reference updated in Pass 3)
- `res:P8.S5.R18.L21` (added in Pass 3; proof repaired by referee)
- `res:P8.S5.R18.L22` (added in Pass 3)
- `res:P8.S5.R18.L23` (added in Pass 3; statement and proof notation repaired by referee)
- `res:P8.S5.R18.L24` (added in Pass 3; statement and proof repaired by referee)
- `res:P8.S5.R18` (proof Step 2 updated in Pass 3; proof Steps 2 and 4 repaired by referee)
- `res:P8.S5.R18.ledger` (narrowed in Pass 3; item descriptions and full Lean names repaired by referee)

---

## CHANGED BY THE REFEREE

- Preamble paragraph "Sizes of Gram matrices" (defined $\varrho_l = \rd_E^{-(r_S+1-l)}$, $\abs{D_l(Z)}_\tau = \abs{\tau(D_l^{\mathrm{raw}}(Z))}\rd_E^{-2\sum_{a=1}^l(r_S+1-a)}$, and $\hat Z^{\pm}$)
- `res:P8.S5.R18.L15` (proof Steps 2 and 3)
- `res:P8.S5.R18.L16` (proof parts (iv) and (iii))
- `res:P8.S5.R18.L17` (statement and proof Step 2)
- `res:P8.S5.R18.L18` (statement)
- `res:P8.S5.R18.L19` (statement)
- `res:P8.S5.R18.L20` (statement parts (a) and (b))
- `res:P8.S5.R18.L6` (proof Steps 0 and 4)
- `res:P8.S5.R18.L21` (proof Step 5)
- `res:P8.S5.R18.L23` (statement and proof notation)
- `res:P8.S5.R18.L24` (statement parts (a)--(b) and proof Steps 1--3)
- `res:P8.S5.R18` (proof Steps 2 and 4)
- `res:P8.S5.R18.ledger` (items (1) and (2))

---

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv`: add `res:P8.S5.R18.L14` through `res:P8.S5.R18.L24` (lemmas, `P8_S5_g`).
- `paper/tex/sections/P8_S5_f.tex` (optional cross-link): `res:P8.S5.R14.L9`~(i) is now proved in full by `res:P8.S5.R18.L14`.
