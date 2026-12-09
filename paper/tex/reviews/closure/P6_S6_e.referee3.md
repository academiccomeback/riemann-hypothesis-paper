# Pass 3 Independent Referee Report: `P6_S6_e`

Independent blind-unfolding referee audit of Pass 3 on `paper/tex/sections/P6_S6_e.tex` (unit `P6.S6.R42`).
Blind Lean unfolding was completed and recorded in `paper/tex/build/scratch_ref3_P6_S6_e/blind_lean_notes.md` BEFORE reading `P6_S6_e.closure.md`, `P6_S6_e.evidence.md`, or `P6_S6_e.tex`.

Summary of pre-repair verdicts on the closer's Pass 3 text:
- Numbered results audited: **25** (plus 5 changed remark labels `L8led`, `L9led`, `L12led`, `L14led`, `L15led` omitted from `closure.md`, and `Ledger`).
- Pre-repair statement verdicts: **16 EXACT**, **2 DEVIATION**, **7 WRONG**, **0 NOT CHECKED** (all 9 faulty statements repaired in place).
- Pre-repair proof/ledger findings: **4 blockers** (disguised outlines in prematurely closed Ledgers `L8led`, `L9led`, `L12led`, `L15led`), **9 majors** (concrete mathematical errors, inverted dichotomies, sign/formula errors, and 1 non-existent `\LeanRef`), **5 minors**.
- Post-repair status: all 9 statement faults and all 9 major proof bugs repaired in place; `L14led` verified genuinely closed via `L35`; `L8led`, `L9led`, `L12led`, `L15led` honestly restored as `[Ledger]` remarks (total **6** Ledger remarks after repair). Build `P6_S6_e_g`: **OK**, **86 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 missing characters**, **0 non-ASCII**, pure CRLF, **0 missing `\LeanRef`s**.

---

## STATEMENT AUDIT

Pre-repair verdicts for all 25 numbered results (with verbatim `rhq.py` evidence for every `DEVIATION` and `WRONG`, followed by the repair applied):

1. **`res:P6.S6.R42.L24`** (`GlobalTheory.SeeSaw.TDat` et al., added, definition) — **WRONG** (repaired)
   - **Faults in closer's text**:
     1. `(a)` inverted `FF` and `FFStar`: text wrote "summing over pairs with fixed kernel (resp. fixed lattice)" and restricted to equivariant functions, whereas `FF` sums over `withLat P₁.ker` (fixed **lattice** `Λ_P = ker P₁`, weight `+cross`) and `FFStar` sums over `withKer P.lat` (fixed **kernel** `ker P₁ = Λ_P`, weight `-cross`), acting on arbitrary functions `Pair → M`.
     2. `(e)` GR3/GR4 said "**conjugation** by $\mathbf b_j(g_{\mathsf f})$" and "**conjugation** by $\mathbf b_T(g_{\mathsf f})$", whereas `MovedTo` is **left multiplication** `(mt V g * b).map p.π = M`.
     3. `(c)` PT2 described `SplitPt.UnitAA` as "unit archimedean/ideal scaling", whereas `UnitAA` is preservation of local integrality under $\xi_0^{\pm 1}$ and equality `latA = latV` at $v(p_i)$.
     4. `(c)` PT4 omitted the non-zero norm clause `star ζ ⬝ᵥ L.gram *ᵥ ζ ≠ 0` of `IsLineVec`; `(c)` PT7 omitted explicit membership of $\beta_m(i)^{-1}\gamma_0(i)(q^{-1}e_*)$ in $\Lambda_{Q_m(i)}$; `(c)` S2 omitted the exact four-lattice tuples for BF/FB steps; `(c)` S3 omitted self-duality of $L_z'$ and the exact $\tau_j$-lattice-map clause; `(d)` `GLoc.Chars` omitted the exact inverse signs (`χV⁻¹` vs `μ`, `χW` vs `μ'` with `μ'·μ = 1` on units); `(e)` GR5 erroneously said "upper-left entries" whereas `framePos` indexes all $r = k + (s+1)$ coordinates.
   - **Verbatim Lean source (`rhq.py`)**:
```lean
Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/HasConductorMulShift.lean: 658 lines; showing 74-82
    74|   ∑ c : 𝓀[k]ˣ, χ (-(c : 𝓀[k])) • dia c⁻¹
    75| 
    76| def FF (q : Unif k) (χ : AddChar 𝓀[k] ℂ) : Module.End ℂ (Form k n M) :=
    77|   sumOp (fun P₁ => withLat P₁.ker) fun P₁ P => χ (cross q P₁ P)
    78| 
    79| def FFStar (q : Unif k) (χ : AddChar 𝓀[k] ℂ) : Module.End ℂ (Form k n M) :=
    80|   sumOp (fun P => withKer P.lat) fun P P₁ => χ (-cross q P₁ P)
    81| 
    82| variable (q : Unif k) (χ : AddChar 𝓀[k] ℂ) (φ : Form k n M)
```
```lean
Development/AbelianVarietyTheory/Definitions/LatticeFrames/IsCombAt.lean: 249 lines; showing 148-155
   148| variable {D : D7} {u : D.what₂.Word}
   149| 
   150| def MovedTo {k : Type} [Field k] [ValuativeRel k] [TopologicalSpace k] [IsNonarchimedeanLocalField k] (p : Place D k) (V : HSp D) (g : GA D V) (β : GL (Fin V.rank) (Lev.EAf D))
   151|     (M : Matrix (Fin V.rank) (Fin V.rank) k) : Prop :=
   152|   ∀ b : Matrix (Fin V.rank) (Fin V.rank) (AE D), b.map (toEAf D) = β.val → (mt V g * b).map p.π = M
   153| 
   154| structure GAt (d : Dat D u) (τ : ∀ j h, Matrix (Fin (d.bes j 0 h).L.rank) (Fin d.Lz.rank) D.host.E)
   155|     (PP : Formalism.L2.DIV.Pl D.host.E) where
```
```lean
Development/AbelianVarietyTheory/Definitions/LatticeFrames/IsSumFrame.lean: 242 lines; showing 155-160
   155| 
   156| def SplitPt.UnitAA : Prop :=
   157|   (∀ a ∈ intAt D (· = p.v), incA D D.host.xi0 * a ∈ intAt D (· = p.v) ∧ incA D D.host.xi0⁻¹ * a ∈ intAt D (· = p.v)) ∧
   158|     ∀ (S : HSp D) (L : Lat S), latA S L (· = p.v) = latV S L (· = p.v)
   159| 
   160| structure Frame (S : HSp D) (n : Type) [Fintype n] [DecidableEq n] where
```
   - **Repair**: Corrected `FF`/`FFStar`, `MovedTo` (left multiplication), `UnitAA`, `IsLineVec`, `PT7`, `S2`, `S3`, `GLoc.Chars`, and `GR5` in place.

2. **`res:P6.S6.R42.L25`** (`GlobalTheory.T.exists_isAt_of_placed_framed`, added, lemma; with rewritten preceding definition of "matches") — **WRONG** (repaired)
   - **Fault in closer's text**: The rewritten definition of "matches" immediately preceding `L25` stated that "conjugation by $\tau^{-1}$ carries the base level $(J_0,\chi_0)$ to the row level $(K_2,\chi_2)$". In Lean, `Matches` unfolds to `ConjLevel t⁻¹ J χ rowJ rowChi`, where `ConjLevel g` conjugates by `g⁻¹` (hence by `t`, NOT `t⁻¹`!) and `rowChi` has a complex conjugate `star (X.chi2 ...)`, so $\kappa \in J_0 \iff \tau\kappa\tau^{-1} \in K_2$ and $\chi_0(\kappa) = \overline{\chi_2(\tau\kappa\tau^{-1})}$.
   - **Verbatim Lean source (`rhq.py`)**:
```lean
Development/AbelianVarietyTheory/Definitions/LatticeFrames/ThetaIdentityOfMapsAll.lean: 183 lines; showing 70-75
    70| def rowChi (k : GA D (D.sp.Y 0)) : ℂ := star (X.chi2 (iotaX X h k).2)
    71| 
    72| def Matches (J : Set (GA D (D.sp.Y 0))) (χ : GA D (D.sp.Y 0) → ℂ) (t : GA D (D.sp.Y 0)) : Prop :=
    73|   t ∈ GfC (D.sp.Y 0) ∧ ConjLevel t⁻¹ J χ (rowJ X h) (rowChi X h)
    74| 
    75| def evS (t : GA D (D.sp.Y 0)) (F : GA D (D.sp.Y 0) → ℂ) : X.B.I.GA → ℂ := fun x => F ((iotaX X h).symm x * t)
```
```lean
Formalism/LocalToGlobal/IndefiniteReal/EvalTieTOne.lean: 36 lines; showing 14-17
    14| def ConjLevel (t : GA D (D.sp.Y 0)) (J : Set (GA D (D.sp.Y 0))) (χ : GA D (D.sp.Y 0) → ℂ)
    15|     (J' : Set (GA D (D.sp.Y 0))) (χ' : GA D (D.sp.Y 0) → ℂ) : Prop :=
    16|   ∀ k, (k ∈ J ↔ t⁻¹ * k * t ∈ J') ∧ (k ∈ J → χ' (t⁻¹ * k * t) = χ k)
    17|
```
   - **Repair**: Corrected the definition of "matches" preceding `L25` to conjugation by $\tau$ and complex-conjugated character $\overline{\chi_2}$.

3. **`res:P6.S6.R42.L26`** (`GlobalTheory.T.placed_bessel_pair_relation_alt`, added, lemma) — **EXACT** (matches `placed_bessel_pair_relation_alt` and `placed_bessel_pair_identity_alt` once "matches" is fixed above).

4. **`res:P6.S6.R42.L8`** (`GlobalTheory.T.exists_botDat_of_placedP_framed`, reported_only, lemma) — **EXACT** (statement unchanged).

5. **`res:P6.S6.R42.L27`** (`GlobalTheory.T.all_true_family_geometry_alt`, added, lemma) — **WRONG** (repaired)
   - **Faults in closer's text**: Clause `(b)` used raw Lean field dot-notation `(g.x, g.\mathrm{vac}, c_0)` in the printed statement and omitted the non-zero norm hypothesis $\zeta_0^* G_{L_z} \zeta_0 \ne 0$ (and $\rk L_z = 1$) of `IsLineVec g.Lz ζ₀`.
   - **Verbatim Lean source (`rhq.py`)**:
```lean
[def] GlobalTheory.MixPer.IsLineVec  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittSmallGroupEmbeddingMemPointwiseStabilizerIso.lean:484-485, dom=1)
   484| def IsLineVec (L : HSp D) (ζ : Fin L.rank → D.host.E) : Prop := L.rank = 1 ∧ star ζ ⬝ᵥ L.gram *ᵥ ζ ≠ 0
```
   - **Repair**: Replaced raw dot-notation with pure mathematical notation and restored $\zeta_0^* G_{L_z} \zeta_0 \ne 0$ and $\rk L_z = 1$ in `(b)`.

6. **`res:P6.S6.R42.L28`** (`GlobalTheory.GeoExists.core_data_of_point`, added, lemma) — **DEVIATION** (repaired)
   - **Fault in closer's text**: Inside the contravariant $\mathcal R$-hypothesis, omitted both `v.τ = y.τ` and the Gram-matrix scaling `(v.τ j h)ᴴ * ((bes j 0 h).L.gram * v.τ j h) = -(ξ₀ * star ξ₀) • Lz.gram` (leaving `L28` strictly weaker than Lean and breaking `L9`'s invocation of `L27(b)`), and omitted explicit $\rk L_z = 1$.
   - **Verbatim Lean source (`rhq.py`)**:
```lean
Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CoreDataOfPoint.lean: 149 lines; showing 52-70
    52| theorem core_data_of_point (hD : GlobalTheory.Published.DiscreteSeriesCover) (hH : GlobalTheory.Published.HarishChandraModules) (hPk : _root_.GlobalTheory.Fam.PackageHypotheses W)
    53|     (hTy : GlobalTheory.Core.Mi.IsTypePlaces (_root_.GlobalTheory.Fam.pk_z W).Pg) (hT0 : ((D.mem u).A.T : ℕ) ≠ 0)
    54|     (hGT : ∀ PP ∈ (_root_.GlobalTheory.Fam.pk_z W).Pg, (((D.mem u).A.T : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal) (hQG : ∀ PP, _root_.GlobalTheory.Fam.QAllAlt W PP → PP ∉ (_root_.GlobalTheory.Fam.pk_z W).Pg)
    55|     (jj : SmT (_root_.GlobalTheory.Fam.pk_z W).MX →ₗ[ℂ] (Formalism.L2.Forms.FrP D → ℂ)) (hjj : _root_.GlobalTheory.Fam.LeadingReadAt W u jj 1)
    56|     (a : XGeo D) (c₀ : ℕ → ℂ) (hx : ∀ j, j ≤ D.R.m → (a.x j).Is) (hbT : a.bT = 1) (hLT : a.LT = (_root_.GlobalTheory.Fam.pk_z W).ΛX)
    57|     (hline : IsLineVec a.Lz a.ζ₀) (hn : star a.ζ₀ ⬝ᵥ a.Lz.gram *ᵥ a.ζ₀ = (((D.mem u).A.T : ℕ) : D.host.E))
    58|     (horth : ∀ n (h : n = D.R.m) (x : GlobalTheory.FinPl.Pl D), (((D.mem u).A.T : ℕ) : 𝓞 D.host.F) ∉ x.asIdeal →
    59|       ∃ LZ : GlobalTheory.FinPl.Lat a.Lz, IsSelfDualC _ LZ ∧ GlobalTheory.FinPl.OrthAt (a.oT n h) (a.x n).L a.LT LZ x)
    60|     (hloc : ∀ PP, PP ∈ (_root_.GlobalTheory.Fam.pk_z W).Pg ∨ _root_.GlobalTheory.Fam.QAllAlt W PP → ∃ s : LocX a (_root_.GlobalTheory.Fam.pk_z W).βX PP,
    61|       (∀ j hj, IsStdFr GlobalTheory.SymBridge.xPos (s.FX j hj)) ∧ IsStdFr GlobalTheory.SymBridge.zPos s.FT)
    62|     (R : ∀ (k : Type) [Field k] [ValuativeRel k] [TopologicalSpace k] [IsNonarchimedeanLocalField k] (ι : Type)
    63|       (p : ι → GlobalTheory.FinPl.SplitPt D k), (∀ j i, GlobalTheory.FinPl.Frame (p i) (D.sp.X j) (Fin (D.sp.X j).rank)) →
    64|         (∀ j, ι → GlobalTheory.LatPair.Pair k (Fin (D.sp.X j).rank)) → Prop)
    65|     (hpre : ∀ (y : YRat a) (m : YMeas y) (b) (v : VCom (commOf (_root_.GlobalTheory.Fam.pk_z W) u (mkGeo m b))), v.NT = (_root_.GlobalTheory.Fam.pk_z W).ΛX →
    66|       (∀ p, p ∈ v.tP ↔ (((D.mem u).A.T : ℕ) : 𝓞 D.host.F) ∈ p.asIdeal) → v.τ = y.τ → y.Tau (-D.host.xi0 ^ (D.R.m / 2)) →
    67|       ∃ (k : Type) (_ : Field k) (_ : ValuativeRel k) (_ : TopologicalSpace k) (_ : IsNonarchimedeanLocalField k) (ι : Type)
    68|         (o : GlobalTheory.SeeSaw.TDat (commOf (_root_.GlobalTheory.Fam.pk_z W) u (mkGeo m b)) k ι), PreT v o ∧ o.ζ₀ = a.ζ₀ ∧ R k ι o.p o.β o.Q) :
    69|     ∃ A : _root_.GlobalTheory.Fam.GeometricFamily W u, A.Is ∧ A.c₀ = c₀ ∧ _root_.GlobalTheory.GeoExists.geometricDatumOfFamily A = a ∧ Framed A.d.B ∧ R A.k A.ι A.o.p A.o.β A.o.Q := by
    70|   obtain ⟨y, Bt, h0, hτ, hlev, had, hfr, -, hz⟩ := _root_.GlobalTheory.T.line_vector_bessel_existence_alt W u hPk a hline hn
```
   - **Repair**: Restored `v.τ = y.τ`, the Gram-matrix scaling hypothesis, and $\rk L_z = 1$ in `L28`.

7. **`res:P6.S6.R42.L9`** (`GlobalTheory.T.all_true_family_datum_alt`, reported_only, lemma) — **EXACT** (statement unchanged).

8. **`res:P6.S6.R42.L29`** (`GlobalTheory.T.seeSawUnfoldedVacuaOfShape_proof`, added, lemma) — **DEVIATION** (repaired)
   - **Fault in closer's text**: Equated `(PL6)` (`VacLaw`) with arbitrary $P$ disjoint from $P_T(\mathfrak v)$, whereas `VacOfShape` states `(PL6)` specifically for `P = (· ∉ v.tP)` (the complement of $P_T(\mathfrak v)$).
   - **Verbatim Lean source (`rhq.py`)**:
```lean
[def] GlobalTheory.SeeSaw.VacOfShape  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/VacOfShape.lean:110-113, dom=1)
   110| def VacOfShape (D : D7) : Prop :=
   111|   ∀ (c : Comm D) (v : VCom c) (k : Type) [Field k] [ValuativeRel k] [TopologicalSpace k] [IsNonarchimedeanLocalField k] (ι : Type) (o : TDat c k ι),
   112|     c.Is → v.Is → ShapeOff v o → ∀ t : Tup c, VacLaw (t := t) v
```
```lean
[def] GlobalTheory.SeeSaw.VacLaw  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/PlaceLaws.lean:199-206, dom=1)
   199| def VacLaw : Prop :=
   200|   (∀ j σ (h : j + 2 * (σ + 1) + 2 = D.R.m) Ψ₁ Ψ₂, Vac c.ψ _ _ (v.N j) (v.N (j + 1)) (· ∉ v.tP) Ψ₁ →
   201|     Vac c.ψ _ _ (v.N (j + 1)) (v.N (j + 1 + 1)) (· ∉ v.tP) Ψ₂ →
   202|     BiVacAt c.ψ (c.x j).L (c.x (j + 1)).L (c.x (j + 1 + 1)).L (· ∉ v.tP) (c.ctr j σ h (t.sBF j (σ + 1) h) (t.sFB j σ h) Ψ₁ Ψ₂)) ∧
   203|   ∀ j (h : j + 2 * 0 + 2 = D.R.m) Ψ₁ Ψ₂, Vac c.ψ _ _ (v.N j) (v.N (j + 1)) (· ∉ v.tP) Ψ₁ →
   204|     Vac c.ψ _ _ (v.N (j + 1)) v.NT (· ∉ v.tP) Ψ₂ →
   205|     BiVacAt c.ψ (c.x j).L (c.x (j + 1)).L (c.x (j + 1 + 1)).L (· ∉ v.tP) (c.lst j h (v.τ j h) (t.sBF j 0 h) Ψ₁ Ψ₂)
```
   - **Repair**: Clarified that `(PL6)` is the case $P = \{x : x \notin P_T(\mathfrak v)\}$ (while noting the stronger statement holds for every $P$ disjoint from $P_T(\mathfrak v)$).

9. **`res:P6.S6.R42.L30`** (`GlobalTheory.T.seesaw_support_off_level_of_lattice_shape`, added, lemma) — **EXACT**.

10. **`res:P6.S6.R42.L31`** (`GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level`, added, lemma) — **EXACT**.

11. **`res:P6.S6.R42.L32`** (`GlobalTheory.T.seesaw_levelPrime_law_all_tuples`, added, lemma) — **EXACT**.

12. **`res:P6.S6.R42.L12`** (`GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws`, reported_only, lemma) — **EXACT** (statement unchanged).

13. **`res:P6.S6.R42.L33`** (`GlobalTheory.T.true_geometry_row_pair_relation_alt_alt_alt`, added, lemma) — **EXACT** (verified `(in fact \varrho_j=1)` holds in `DatExists.lean`).

14. **`res:P6.S6.R42.L34`** (`GlobalTheory.T.seeSawIteratedIntegralLawLastSteps_of_localFactorisation`, added, lemma) — **EXACT**.

15. **`res:P6.S6.R42.L13`** (`GlobalTheory.T.true_geometry_family_invariance_alt`, reported_only, lemma) — **EXACT** (statement unchanged).

16. **`res:P6.S6.R42.L35`** (`GlobalTheory.T.true_geometry_local_data_alt`, added, lemma) — **EXACT**.

17. **`res:P6.S6.R42.L14`** (`GlobalTheory.T.placed_p_of_true_geometry`, reported_only, lemma) — **EXACT** (statement unchanged).

18. **`res:P6.S6.R42.L36`** (`GlobalTheory.T.quadratic_family_level_identity_alt`, added, lemma) — **WRONG** (repaired)
   - **Fault in closer's text**: Used raw Lean identifier `\mathrm{offP}(\mathfrak v,\mathfrak w)` in the printed statement instead of defining/citing $P_{\mathrm{off}}$.
   - **Verbatim Lean source (`rhq.py`)**:
```lean
Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/OffLev.lean: 203 lines; showing 157-165
   157| theorem main_alt_alt : ∀ (D : D7) (L : SizeData₂ D) (hT : GatTies D) (Gi : Formalism.MainNotions.G.Inst D L) (Gl : Formalism.MainNotions.G.LatInst D) (Kc : Formalism.MainNotions.G.Consts) (Yd : DivX D) (cX : ExtraC) (ex : Extra D L hT Gi Gl Kc Yd cX) (W : _root_.GlobalTheory.MiS.RealPackAlt ex) (u : D.what₂.Word) (f : _root_.GlobalTheory.Fam.FamilyCharacter W u), _root_.GlobalTheory.Fam.PackageHypotheses W → f.RowOK → ∀ v : VCom f.c, v.Is → _root_.GlobalTheory.Fam.CommutingVectorTie f v → ∀ (n : ℕ) (G : Fin n → GLoc v) (pl : Fin n ≃ (_root_.GlobalTheory.Fam.pk_z W).Pg), GPin G → _root_.GlobalTheory.Fam.LocalGroupReading f G pl → ∀ t (w : VTup (f.t t)) (F : GlobalTheory.QPl.QFam v (f.t t)), (f.t t).Is → F.Pins w → _root_.GlobalTheory.Fam.QLevAlt f F → (∀ i, (G i).Chars (f.t t)) → (∀ j, j < D.R.m → ∀ (X : (f.t t).CC j) x, ∀ a ∈ GinfC _, (∀ i, (F.Q i).Typed j (rTrans (a * v.b j) (X.1 x))) ∧ ∀ κ, GlobalTheory.FinPl.InK _ (v.N j) (offP v w) κ → rTrans κ (rTrans (a * v.b j) (X.1 x)) = rTrans (a * v.b j) (X.1 x)) ∧ (∀ j, j + 1 < D.R.m → ∀ k ∈ v.JG (j + 1), ∃ a : ℂ, a ≠ 0 ∧ (∀ g, GlobalTheory.FinPl.Vac f.c.ψ _ _ (v.N j) (v.N (j + 1)) (· ∈ v.gP) g → (f.t t).om j (1, k) (comb f.c.ψ _ _ (v.eG j) g) = a⁻¹ • comb f.c.ψ _ _ (v.eG j) g) ∧ (j + 1 + 1 < D.R.m → ∀ g, GlobalTheory.FinPl.Vac f.c.ψ _ _ (v.N (j + 1)) (v.N (j + 1 + 1)) (· ∈ v.gP) g → (f.t t).om (j + 1) (k, 1) (comb f.c.ψ _ _ (v.eG (j + 1)) g) = a • comb f.c.ψ _ _ (v.eG (j + 1)) g) ∧ ∀ (X : (f.t t).CC (j + 1)) x, rTrans k (rTrans (v.b (j + 1)) (X.1 x)) = a • rTrans (v.b (j + 1)) (X.1 x)) ∧ TopSph (t := f.t t) v := by
   158|   intro D L hT Gi Gl Kc Yd cX ex W u f hP hR v hv hV n G pl hGP hGR t w F ht hFP hQL hch
   159|   have hθ : IsInfFam f.c.θ := W.Q.charW.base.models.inf
   160|   have hc : IsStdChar D f.c.ψ (-1) := W.Q.stdChar
   161|   have hGLv := fun j (hj : j + 1 < D.R.m) k hk a ha => _root_.GlobalTheory.RowLevel.g_lev_alt hv hV hGP hGR t (j + 1) hj k hk a ha
   162|   refine ⟨fun j hj X x a ha => ⟨fun i => ?_, fun κ hκ => ?_⟩, fun j hj k hk => ?_, fun X x κ hκ => ?_⟩
   163|   · intro d h y
   164|     have hKO := (F.Q i).le j d h y.2
   165|     have hm := (hQL.mid i j d h hj y.1 hKO)
```
   - **Repair**: Replaced `\mathrm{offP}(\mathfrak v,\mathfrak w)` with $P_{\mathrm{off}}$ defined inline as the finite places of $F$ outside $P_G(\mathfrak v) \cup Q(\mathfrak w)$.

19. **`res:P6.S6.R42.L37`** (`GlobalTheory.T.nonzero_scalars_roots_of_unity_alt`, added, lemma) — **WRONG** (repaired)
   - **Fault in closer's text**: Used undefined forward predicates "the rational vector condition" and "the vector function condition" (only informally glossed 700 lines later in `Ledger`).
   - **Verbatim Lean source (`rhq.py`)**:
```lean
Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TrueW.lean: 123 lines; showing 78-86
    78| def RationalVectorCondition {t : W.P.T} (w : VTup (f.t t)) : Prop :=
    79|   (∀ j, j + 1 < D.R.m → ∀ d, _root_.GlobalTheory.Fam.IsDivisorRational W t j ((_root_.GlobalTheory.Fam.pk_z W).MY (j + 1)) ((_root_.GlobalTheory.Fam.pk_z W).ΛY (j + 1)) ((_root_.GlobalTheory.Fam.pk_z W).βY (j + 1)) ((_root_.GlobalTheory.Fam.pk_z W).vac j) d →
    80|     ∀ g, GlobalTheory.FinPl.Vac f.c.ψ _ _ ((_root_.GlobalTheory.Fam.pk_z W).ΛY j) ((_root_.GlobalTheory.Fam.pk_z W).ΛY (j + 1)) (· ∈ w.Q) g →
    81|       (f.t t).om j (f.g.b j, f.g.b (j + 1)) (comb f.c.ψ _ _ d g) =
    82|         comb f.c.ψ _ _ (w.eQ j) ((f.t t).om j (f.g.b j, f.g.b (j + 1)) g)) ∧
    83|   ∀ j h d, _root_.GlobalTheory.Fam.IsDivisorRational W t (j + 1) (_root_.GlobalTheory.Fam.pk_z W).MX (_root_.GlobalTheory.Fam.pk_z W).ΛX (_root_.GlobalTheory.Fam.pk_z W).βX (vacT (_root_.GlobalTheory.Fam.pk_z W) j h) d →
    84|     ∀ g, GlobalTheory.FinPl.Vac f.c.ψ _ _ ((_root_.GlobalTheory.Fam.pk_z W).ΛY (j + 1)) (_root_.GlobalTheory.Fam.pk_z W).ΛX (· ∈ w.Q) g →
    85|       (f.t t).omT j h (f.g.b (j + 1), f.g.bT) (comb f.c.ψ _ _ d g) =
    86|         comb f.c.ψ _ _ (w.eQT j h) ((f.t t).omT j h (f.g.b (j + 1), f.g.bT) g)
```
```lean
Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/GVec.lean: 44 lines; showing 27-31
    27| def VectorFunctionCondition (v : VCom f.c) {t : W.P.T} (w : VTup (f.t t)) (sc : ℕ → ℂ) : Prop :=
    28|   (∀ j, j + 1 < D.R.m → ∀ P, ∀ a ∈ GinfC _, ∀ a' ∈ GinfC _, (f.t t).om j (a * v.b j, a' * v.b (j + 1)) ((f.t t).pt j P) =
    29|     sc j • comb f.c.ψ _ _ (v.eG j) (comb f.c.ψ _ _ (w.eQ j) (v.Ψ j P a a'))) ∧
    30|   ∀ j h P, (f.t t).omT j h (v.b (j + 1), v.bT) ((f.t t).ptT j h P) =
    31|     sc (j + 1) • comb f.c.ψ _ _ (v.eGT j h) (comb f.c.ψ _ _ (w.eQT j h) (v.ΨT j h P))
```
   - **Repair**: Explicitly unfolded both predicates inside the statement of `L37`.

20. **`res:P6.S6.R42.L38`** (`GlobalTheory.SeeSaw.ClsPinD` et al., added, definition) — **WRONG** (repaired)
   - **Faults in closer's text**:
     1. In `(b)`(CK1) and `(c)`, wrote double-coset quotients $\U(X_j)(F)\backslash\U(X_j)(\A)/U_j(\beta)$ and $\U(\Upsilon)(F)\backslash\U(\Upsilon)(\A)/U_T$, **omitting the archimedean factors $\U(X_j)(F_\infty)$ and $\U(\Upsilon)(F_\infty)$** (without which the quotient is infinite!) and omitting that $U_j(\beta), U_T$ are compact open in the finite-adelic groups and $h_j(\beta), h_T$ are finite-adelic (`IsReps`).
     2. Omitted continuity and group-homomorphism clauses of `OntoUni`; misplaced "non-zero" into the raw data of `sc_j` in `(a)`.
     3. Left 9 raw undefined Lean identifiers in the printed definition (`DomWeight`, `shiftOf`, `ValC`, `FP`, `evalAt`, `stabOrd`, `subY`, `volLev`, `V_n`) and omitted the totality conventions (`0⁻¹ = 0`, `∞ ↦ 0`).
   - **Verbatim Lean source (`rhq.py`)**:
```lean
Development/AbelianVarietyTheory/Definitions/LatticeFrames/StabOrd.lean: 129 lines; showing 29-36
    29| structure IsReps (V : HSp D) (U : Subgroup (GA D V)) {cl : Type} (h : cl → GA D V) : Prop where
    30|   le : U ≤ GfC V
    31|   cpt : IsCompact (U : Set (GA D V))
    32|   opn : IsOpen ((U.subgroupOf (GfC V) : Subgroup (GfC V)) : Set (GfC V))
    33|   fin : ∀ c, h c ∈ GfC V
    34|   dec : ∀ g, ∃ γ ∈ GQ V, ∃ c, ∃ k ∈ GinfC V, ∃ κ ∈ U, g = γ * (h c * k) * κ
    35|   uniq : ∀ c c', ∀ γ ∈ GQ V, ∀ k ∈ GinfC V, ∀ κ ∈ U, h c' = γ * (h c * k) * κ → c = c'
    36|
```
```lean
Development/AbelianVarietyTheory/Definitions/LatticeFrames/EvalAtOneExtremalMul.lean: 115 lines; showing 38-43
    38| structure OntoUni {K : Type} [Group K] [TopologicalSpace K] (r : K → ι → Matrix (Fin a) (Fin a) ℂ) : Prop where
    39|   cont : Continuous r
    40|   mul : ∀ k k' τ, r (k * k') τ = r k τ * r k' τ
    41|   uni : ∀ k, IsUni (r k)
    42|   onto : ∀ u, IsUni u → ∃ k, r k = u
    43|
```
   - **Repair**: Rewrote `L38` in pure mathematics with explicit archimedean double-coset factors, compact open finite-adelic subgroups, continuity/homomorphism clauses, totality conventions, and zero raw Lean identifiers.

21. **`res:P6.S6.R42.L39`** (`GlobalTheory.T.cls_pin_d_of_true_family`, added, lemma) — **EXACT**.

22. **`res:P6.S6.R42.L40`** (`GlobalTheory.T.seeSawKernelLiftCombination_of_definiteClassData`, added, lemma) — **EXACT**.

23. **`res:P6.S6.R42.L41`** (`GlobalTheory.FinPl.RamUnit.ramUnitary_holds` et al., added, lemma) — **WRONG** (repaired)
   - **Faults in closer's text**: Clause `(iv)` used $c_L(\mathsf o,j)$ which was never defined anywhere in the paper; clause `(i)` wrote $\bar\chi$ for `resChar χ hχ q` on the same line as complex conjugation bars.
   - **Verbatim Lean source (`rhq.py`)**:
```lean
Development/AbelianVarietyTheory/Definitions/LatticeFrames/TailRd.lean: 54 lines; showing 30-48
    30| variable {k : Type} [Field k] [ValuativeRel k] [TopologicalSpace k] [IsNonarchimedeanLocalField k] {ι : Type} (o : TDat c k ι)
    31| 
    32| def TDat.cL (o : TDat c k ι) (j : ℕ) : ℂ :=
    33|   ((((resCard k : ℝ) ^ ((((c.X (j + 1)).rank : ℝ) - (c.X j).rank) / 2) : ℝ) : ℂ)) ^ o.I.length
    34| 
    35| def LiftS (t : Tup c) : Prop :=
    36|   ∀ j, j < D.R.m → ∀ α γ P, ∀ φ ∈ o.Ram j, (t.ker j α γ).lift c.ψ c.θ (c.x j) (c.x (j + 1)) P φ ∈ o.Ram (j + 1) ∧
    37|     ∀ η : ι → 𝓀[k]ˣ, o.S (fun _ => η) (j + 1) ((t.ker j α γ).lift c.ψ c.θ (c.x j) (c.x (j + 1)) P φ) =
    38|       o.cL j • (t.ker j α γ).lift c.ψ c.θ (c.x j) (c.x (j + 1)) P (o.S (fun _ => η) j φ)
    39| 
    40| structure ReadS (t : Tup c) (ε : ℕ → ι → 𝓀[k]ˣ) (S₀ : (ι → 𝓀[k]ˣ) → t.Col 0 → t.Col 0) : Prop where
    41|   ram : ∀ j, j ≤ D.R.m → ∀ ψ ∈ t.Ram j, ∀ α y, t.rd j α ψ y ∈ o.Ram j
    42|   S : ∀ j, j + 2 ≤ D.R.m → ∀ ψ ∈ t.Ram j, ∀ α y, t.rd j α (t.S j ψ) y = o.S ε j (t.rd j α ψ y)
    43|   S₀ : ∀ η, ∀ ψ ∈ t.Ram 0, S₀ η ψ ∈ t.Ram 0 ∧ ∀ α y, t.rd 0 α (S₀ η ψ) y = o.S (fun _ => η) 0 (t.rd 0 α ψ y)
    44| 
    45| def TDat.cS (o : TDat c k ι) (n : ℕ) : ℂ := ∏ i ∈ Finset.range n, ∏ j ∈ Finset.range (2 * i), o.cL j
    46| 
    47| def CommX (t : Tup c) (ε : ℕ → ι → 𝓀[k]ˣ) (S₀ : (ι → 𝓀[k]ˣ) → t.Col 0 → t.Col 0) : Prop :=
    48|   ∀ n (h : 2 * n = D.R.m), ∀ ψ ∈ t.Ram 0, ∀ F,
```
   - **Repair**: Defined $c_L(\mathsf o,j) := |\F_{\mathcal K}|^{|I|(\rk X_{j+1}-\rk X_j)/2}$ explicitly in `(iv)` and replaced $\bar\chi$ with $\chi_{\rm res}$ in `(i)`.

24. **`res:P6.S6.R42.L42`** (`GlobalTheory.T.type_data_unit_shift_relation_alt`, added, lemma) — **EXACT**.

25. **`res:P6.S6.R42.L15`** (`GlobalTheory.T.true_geometry_family_column_data_alt`, reported_only, lemma) — **EXACT** (statement unchanged).

Changed remark labels audited (omitted by closer from `closure.md`):
- `res:P6.S6.R42.L8led`, `res:P6.S6.R42.L9led`, `res:P6.S6.R42.L12led`, `res:P6.S6.R42.L15led`: **prematurely closed** (disguised outlines — restored as `[Ledger]` remarks; see `## PROOF REVIEW`).
- `res:P6.S6.R42.L14led`: **verified genuinely closed** via `L35` (after fixing 1 broken `\LeanRef`).

---

## PROOF REVIEW

### Blockers (4 — disguised outlines in prematurely closed Ledgers; all 4 restored as honest `[Ledger]` remarks)

1. **`res:P6.S6.R42.L8led` (`L25` + `L26`, ~450 hidden declarations)**:
   - `L25` delegates `GlobalTheory.LevZero.StabMatch.exists_center_stab_at_of_transport_correction` (`dom = 267`, incl. `loc_level` and `GlobalTheory.T.exists_central_element_homothetic_gluedCores`, `dom = 38`), `GlobalTheory.T.indexZeroLevel_generated_by_local_unipotents` (`dom = 70`), and `GlobalTheory.RowBesChar.rowChi_conj_eq_psiBes` (`dom = 36`) without proving them.
   - `L26`(i) delegates `GlobalTheory.MiTop.line_ideal_atT_alt` (`dom = 77`, via `GlobalTheory.T.placed_bessel_away_places_alt_bis`, `dom = 67`) and `GlobalTheory.T.level_place_frame_exists_alt` (`dom = 26`) in single sentences.
   - **Action**: Restored `res:P6.S6.R42.L8led` to `[Ledger]` with exact entry points and dominator sizes.

2. **`res:P6.S6.R42.L9led` (`L27` + `L28`, ~400 hidden declarations)**:
   - `L28` Step 3 (`GlobalTheory.Fam.LatShape.exists_shape_integral_in_normal_frames_alt`, `dom = 371`) delegates `GlobalTheory.T.exists_lattices_goodPosition_all_places` (`dom = 95`) in one sentence and completely omits the 174-declaration verification (`local_component_measure_{bound,scalar,equation,relation}_alt`, `dom = 77, 39, 39, 19`) that integrality in the normal frames yields `(S2)` and `(S3)` at $S_{\rm all}$.
   - **Action**: Filled the logical bridge sentence in `L28` Step 3 and restored `res:P6.S6.R42.L9led` to `[Ledger]`.

3. **`res:P6.S6.R42.L12led` (`L29`–`L32`, ~650 hidden declarations)**:
   - `L30` delegates `GlobalTheory.FinPl.suppFirst_all` (`dom = 69`), `GlobalTheory.T.threeOrbits_gluedCore_atPlace` (`dom = 27`), and `GlobalTheory.T.gluedPlace_doubleStep_vanish_targetCoreLattice` (`dom = 29`).
   - `L31` delegates `GlobalTheory.SymChain.allPositions_holds` (`dom = 49`) feeding `gsupp1_all`/`gsupp2_all`.
   - `L32` (`lawLevelPrime_all`, `dom = 566`) delegates `GlobalTheory.T.extensionByZeroAtSplitPlaces_proof` (`dom = 88`), `GlobalTheory.T.contractionOfVacuumCombinations_proof` (`dom = 118`), `GlobalTheory.T.biVacuumOperator_zero_or_left_invertible` (`dom = 30`), and `GlobalTheory.T.lastSeeSawDatumAtSplitPlaces_proof` (`dom = 153`, not even cited in closer's Case 2!).
   - **Action**: Restored `res:P6.S6.R42.L12led` to `[Ledger]`.

4. **`res:P6.S6.R42.L15led` (`L37`, `L39`, `L40`, `L42`, ~750 hidden declarations)**:
   - `L37` Step 2 (`GVecAt.main_alt_alt`, `dom = 202`) delegates `GVecAt.datum_mid_alt` (`dom = 57`, uncited) and `GVecAt.datum_top_alt` / `T.descent_data_top_step_alt` (`dom = 50`/`49`).
   - `L39` (`clsPinD_of_famCol_of_trueW`, `dom = 518`) delegates `T.chartLevelPair_action_finiteDatum_law` (`dom = 94`), `KerTup.kernel_identity_tuple` (`dom = 203`, via `T.thetaKernel_splitPlaces_eq_jet_classicalTheta`, `dom = 174`), `T.exists_rowForm_reading_levelForm_lastSpace` (`dom = 32`), and `AdForm.exists_clsT_of_pinTop` (`dom = 69`).
   - `L40` delegates `T.howeSpan_families_of_places` (`dom = 50`, inside `KJAvg.avg_span`, `dom = 51`) and `T.unitaryAverage_translate_eq_smul_branchingMap` (`dom = 48`).
   - `L42` Step 2 delegates `T.petersson_stepZeroScalarForms_eq_pos_mul_inner` (`dom = 108`, wrapped as `RamStepZero.normStepZero`, `dom = 109`).
   - **Action**: Restored `res:P6.S6.R42.L15led` to `[Ledger]`.

*(By contrast, `res:P6.S6.R42.L14led` via `L35` has every leaf `dom <= 19` and all four steps genuinely proved on the page; it remains CLOSED. `res:P6.S6.R42.L13led` was already honestly kept open by the closer.)*

### Majors (9 — concrete mathematical errors and 1 non-existent `\LeanRef`; ALL 9 repaired in place)

1. **`L25` proof (Step 1 & Step 3)**: Step 1 falsely called the core of $\Lambda_{\rm row}$ "glued" (only $M_{0,r_S}$ is glued in `exists_central_element_homothetic_gluedCores`). Step 3 misdescribed `GlobalTheory.MemMatch.exists_read` as sending elements with trivial reductions into the principal congruence subgroup, whereas `exists_read` produces finite-field conjugating matrices `m` reading $K_2$ in frame $\beta$:
```lean
Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MemRowJIffRTup.lean: 183 lines; showing 121-132
   121|   obtain ⟨m, hm⟩ := GlobalTheory.MemMatch.exists_read W.S.X W.Q.instEq (_root_.GlobalTheory.BaseChain.com_z W).Pg hBot.typ hBot.com.split
   122|     (fun PP => ⟨_, (hBot.loc PP).idem⟩) (show GL (Fin (D.sp.Y 0).rank) (Lev.EAf D) from (_root_.GlobalTheory.Fam.pk_z W).βY 0) ((_root_.GlobalTheory.Fam.pk_z W).ΛY 0) N hN s hSt
   123|   have hin := _root_.GlobalTheory.LevZeroMem.conj_mem_K_two_alt W hPk f B G hBot h0 hBl hAd hTr a₀ hH0 a hac t s ht hs hSt (fun k hk h1 =>
   124|     (hm k hk.1 (parLev_St hk.2.1)).2 fun PP => by rw [h1 PP.1 PP.2, mul_one, mul_inv_cancel]; exact one_mem _)
   125|   have hpat : ∀ g : ∀ PP : (_root_.GlobalTheory.BaseChain.com_z W).Pg, GL (Fin D.R.r) (kP PP.1),
   126|       g ∈ (_root_.GlobalTheory.BaseChain.com_z W).P.H ↔ ∀ PP, GlobalTheory.SymRes.IsPat D.R.rS D.R.k (g PP) :=
   127|     fun g => (hBot.grp g).trans (forall_congr' fun PP => GlobalTheory.LevZero.exists_red_iff_isPat (G PP) PP.1 (hBot.loc PP).idem (g PP))
   128|   rw [hLb] at hlift hin ⊢
   129|   have hlev : ∀ k ∈ GfC (D.sp.Y 0), finE (D.sp.Y 0) k ∈ St (F := D.host.F) (E := D.host.E) (show GL (Fin (D.sp.Y 0).rank) (Lev.EAf D) from (_root_.GlobalTheory.Fam.pk_z W).βY 0) →
   130|       (fun PP : (_root_.GlobalTheory.BaseChain.com_z W).Pg => upperLeftBlock hr' (redFn (show GL (Fin (D.sp.Y 0).rank) (Lev.EAf D) from (_root_.GlobalTheory.Fam.pk_z W).βY 0) PP.1 (finE (D.sp.Y 0) k))) ∈ (_root_.GlobalTheory.BaseChain.com_z W).P.H →
   131|       k ∈ levS (D.sp.Y 0) (show GL (Fin (D.sp.Y 0).rank) (Lev.EAf D) from (_root_.GlobalTheory.Fam.pk_z W).βY 0) (datY (D.sp.Y 0).rank D.R.r D.R.t 0 hr' (_root_.GlobalTheory.BaseChain.com_z W).Pg ∅
   132|         (_root_.GlobalTheory.BaseChain.com_z W).P (_root_.GlobalTheory.BaseChain.com_z W).chi ξ Frm.B) := by
```
   - **Repair**: Corrected both Step 1 and Step 3.

2. **`L27(a)` proof (`VacAll.vacT_twist`)**: Falsely claimed passing to another $(\mu,\omega)$ twists by a finite-order archimedean-trivial character. In Lean, `vacT_twist` uses `weilData_differ_by_splitFac` directly with no finite-order/archimedean hypothesis:
```lean
[theorem] GlobalTheory.AdForm.VacAll.vacT_twist  (Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsConstMovedVacuumAllTuples.lean:23-37, dom=1)
    23| theorem vacT_twist {B : Base} {X : PreX B.toPre} {I : TC B X} {l : I.Laws} {Z : TC.Later B (I.cols l)} {θ : InfFam (I.rec7 l Z)}
    24|     {i : ℕ} {hi : i + 1 ≤ B.R.m} {c₀ : ℂ} {ψ : AddChar (AF (I.rec7 l Z).host.F) ℂ} {μ₀ μ : (AE (I.rec7 l Z))ˣ →* Circle}
    25|     {om₀ om : Om ((I.rec7 l Z).sp.X i) ((I.rec7 l Z).sp.X (i + 1))}
    26|     {vac : WO ((I.rec7 l Z).sp.X i) ((I.rec7 l Z).sp.X (i + 1)) → ℂ} (hv : IsThetaFunO ψ _ _ vac)
    27|     (h0 : IsWeilDatumO ψ _ _ μ₀ μ₀ om₀) (h1 : IsWeilDatumO ψ _ _ μ μ om) (H : VacT I l Z θ i hi c₀ μ₀ om₀ vac) :
    28|     VacT I l Z θ i hi c₀ μ om vac := by
    29|   intro g hg h hh N N' hN hN' x y hx hy
    30|   have e := GlobalTheory.WeilChange.weilData_differ_by_splitFac _ ψ _ _ μ₀ μ₀ μ μ om₀ om h0 h1 g h x y hx hy vac hv
    31|   rw [e, xiS_smul, H g hg h hh N N' hN hN' x y hx hy]
    32|   funext z
    33|   have a1 : (μ₀ x : ℂ) ≠ 0 := Circle.coe_ne_zero _
    34|   have a2 : (μ₀ y : ℂ) ≠ 0 := Circle.coe_ne_zero _
    35|   simp only [splitFacO, Circle.coe_mul, Circle.coe_inv]
    36|   field_simp
```
   - **Repair**: Replaced with the exact splitting-factor cancellation argument.

3. **`L28` proof (Step 3)**: Logical gap — jumped from integrality of $N_1, M_1$ in the normal frames at $S_{\rm all}$ to patching without stating that integrality implies `(S2)` and `(S3)` at $S_{\rm all}$ (`local_component_measure_{bound,scalar,equation}_alt`).
   - **Repair**: Inserted the missing logical bridge and citations.

4. **`L30` proof**: Misstated `(PL3)` (omitted `InK` and vacuum-preservation clauses, and wrote $\operatorname{ctr}_{j,\sigma}(\Psi_1,\omega_{j+1}(1,x)\Psi_2)\ne 0$ instead of `Chain.hand ... Φ₁ Φ₂ φ g h₁ h₂ ≠ 0` with $\varphi\in\mathrm{Ram}^{\rm ad}_j$), and fabricated a character-orthogonality vanishing argument in Step 3 Case 2, whereas Lean proves vanishing from **ramification of $\varphi$** via `gluedPlace_doubleStep_vanish_targetCoreLattice`:
```lean
Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/JacobiToBesselSecondStepFlatSupportRamified.lean: 114 lines; showing 86-112
    86|     by_cases hgl : ∃ i, v = (p i).v
    87|     · obtain ⟨i, rfl⟩ := hgl
    88|       rcases GlobalTheory.T.threeOrbits_gluedCore_atPlace D k (p i) n'' q σ B' Λ.M₂ (a'.α i) (a'.α₀ i) (a'.P i) ad.sdW₀ (sh.gl' i) γ hγ hγp with
    89|         ⟨a₀, ha₀, κ₀, hκ₀, rfl⟩ | ⟨Λ₀, hΛ₀, hmov⟩
    90|       · obtain ⟨r, hr, hrv, κ', hκ', heq⟩ :=
    91|           GlobalTheory.T.besselUnfolding_orbit_mem_parabolic_mul_stabiliser D σ B' Λ.L₂ Λ.M₂ (p i).v ad.monoW nn hnF hnv a₀ ha₀ κ₀ hκ₀ κ hκ
    92|         exact ⟨r, hr, hrv, κ', hκ', hdec.trans heq⟩
    93|       · exfalso
    94|         apply hne
    95|         obtain ⟨M, sdM, hMov, hvacM⟩ :=
    96|           GlobalTheory.T.secondFlatMap_moved_core_lattice_vacuum D ψ σ J B' s₂ Λ.L₁ Λ.M₁ Λ.L₂ Λ.M₂ (p i).v ad (sh.unr _ hv).2 f hf γ hγ
    97|         have hlat : (a'.α₀ i).IsLat M (lastKer Λ₀) ∨ (a'.α₀ i).IsLat M (lastPair q Λ₀).lat := by
    98|           rcases hmov with h | h
    99|           · exact Or.inl (GlobalTheory.T.splitPlaceFrameLattice_of_movedLattice D k (p i) B'.V₀ (n'' ⊕ Fin 1) (a'.α₀ i) γ Λ.M₂ M _ hMov h)
   100|           · exact Or.inr (GlobalTheory.T.splitPlaceFrameLattice_of_movedLattice D k (p i) B'.V₀ (n'' ⊕ Fin 1) (a'.α₀ i) γ Λ.M₂ M _ hMov h)
   101|         obtain ⟨φf, hφf, hφP⟩ := hφ.2 i
   102|         have hz := GlobalTheory.T.gluedPlace_doubleStep_vanish_targetCoreLattice D k (p i) n n' n'' q ψ σ B J B' s₁ s₂ l vL s₂.weil.std (sh.unr _ hv).1
   103|           (sh.unr _ hv).2 Λ.M₀ Λ.M₁ M (a.α i) (a.α₀ i) (b.β i) (a'.α i) (a'.α₀ i) (a.P i) (b.Q i) Λ₀ gd.sdV₀ gd.sdW₀
   104|           sdM (sh.gl i) (sh.mid i) (sh.gl' i).sum hlat Ξ₁ _ hΞ₁ hvacM φf hφf
   105|         rw [hφP] at hz
   106|         rw [hdec, GlobalTheory.T.secondFlatMap_unipotent_stabilizer_translate_scalar D ψ σ J B' s₂ Λ.L₁ Λ.L₂ (p i).v sdL₁ sd₂ gd.tame (sh.unr _ hv).2 f hf nn hnF hnv _ κ hκ,
   107|           GlobalTheory.T.besselDoubleStep_linear_in_secondDatum, hz, smul_zero]
   108|     · obtain ⟨a₀, ha₀, κ₀, hκ₀, rfl⟩ := GlobalTheory.T.unitNormVectors_one_orbit_selfDualLattice_split D σ B' Λ.M₂ v gd.tame ad.sdW₀
   109|         (sh.split v hv fun i h => hgl ⟨i, h⟩) γ hγ hγp
   110|       obtain ⟨r, hr, hrv, κ', hκ', heq⟩ := GlobalTheory.T.besselUnfolding_orbit_mem_parabolic_mul_stabiliser D σ B' Λ.L₂ Λ.M₂ v ad.monoW nn hnF hnv a₀ ha₀ κ₀ hκ₀ κ hκ
   111|       exact ⟨r, hr, hrv, κ', hκ', hdec.trans heq⟩
   112|
```
   - **Repair**: Restated `(PL3)` accurately and replaced Step 3 Case 2 with the true ramification-vanishing mechanism.

5. **`L32` proof (Case 1(d) & Case 2)**: Case 1(d) inverted the dichotomy of `biVacuumOperator_zero_or_left_invertible`, falsely claiming `op₀` is proved non-zero on bi-vacua; Lean explicitly splits on `hz` (`op₀ = 0`, setting `op_j := 0`) vs left-invertible `op'`:
```lean
Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawLevelPrimeLawDoubleStep.lean: 270 lines; showing 222-240
   222|   rcases hInv with hz | ⟨op', hop', hinv⟩
   223|   ·
   224|     have happ : ∀ C, BiOp.app c.ψ (⟨0, Fin.elim0, Fin.elim0⟩ : BiOp (c.X j) (c.X (j + 1)) (c.X (j + 1 + 1))) C = fun _ _ => 0 :=
   225|       fun C => by funext u w; simp [BiOp.app]
   226|     refine ⟨ε, ⟨0, Fin.elim0, Fin.elim0⟩, r, e, hr, fun i => i.elim0, ?_⟩
   227|     intro t _ _ _ Ψ₁ Ψ₂ hΨ₁ hΨ₂
   228|     obtain ⟨f₁, f₂, -, -, -, -, hctr, hC0, -, -⟩ := key t Ψ₁ Ψ₂ hΨ₁ hΨ₂
   229|     have h0 : c.ctr j σ h (t.sBF j (σ + 1) h) (t.sFB j σ h) Ψ₁ Ψ₂ = fun _ _ => 0 := by rw [hctr, hz _ hC0]; rfl
   230|     refine ⟨by rw [happ]; exact biVacAt_zero _ _ _ _ _, fun d d' _ _ φ _ => ?_⟩
   231|     rw [h0, happ, biComb_zero, biComb_zero, biComb_zero]
   232|     simp only [Comm.bl, biLift_zero, smul_zero]
   233|   · refine ⟨ε, op', r, e, hr, hop', ?_⟩
   234|     intro t _ hW hU Ψ₁ Ψ₂ hΨ₁ hΨ₂
   235|     obtain ⟨f₁, f₂, hXi1, hXi2, hf₁, hf₂, hctr, hC0, hov1, hov2⟩ := key t Ψ₁ Ψ₂ hΨ₁ hΨ₂
   236|     have hback : op'.app c.ψ (c.ctr j σ h (t.sBF j (σ + 1) h) (t.sFB j σ h) Ψ₁ Ψ₂) = (GlobalTheory.Unf.contr (B := c.B j (σ + 1) h) (B' := c.B (j + 1 + 1) σ (idx_step h)) (c.lnk j σ h) (c.X (j + 1)) (c.vL j σ h) f₁ f₂) := by
   237|       rw [hctr]; exact hinv _ hC0
   238|     refine ⟨by rw [hback]; exact hC0, fun d d' hd hd' φ hφ => ?_⟩
   239|     rw [hback]
   240|     have hD1 := combAt_extS (fun x => x ∉ v.tP) (c.bes j (σ + 1) h).o (c.X (j + 1)) hd
```
   Case 2 also omitted `GlobalTheory.T.lastSeeSawDatumAtSplitPlaces_proof` (`dom = 153`).
   - **Repair**: Rewrote Case 1(d) with the true dichotomy and added `lastSeeSawDatumAtSplitPlaces_proof` in Case 2.

6. **`L35` proof (Step 1, line 2466)**: Cited **non-existent** `\LeanRef{GlobalTheory.FamTrace.mem_Uloc_badG_alt}` (also listed as `STATEMENT-READ` in `evidence.md`!). Actual declaration:
```lean
[theorem] GlobalTheory.FamTrace.AtG.mem_Uloc_badG_alt  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MemUlocBadG.lean:26-45, dom=17)
    26| theorem mem_Uloc_badG_alt : ∀ {B : GlobalTheory.Mem.Base} {X : GlobalTheory.Mem.PreX B.toPre} {I : TC B X} {l : I.Laws} {Z : TC.Later B (I.cols l)} {L : SizeData₂ (I.rec7 l Z)} {hT : GatTies (I.rec7 l Z)} {Gi : Formalism.MainNotions.G.Inst (I.rec7 l Z) L} {Gl : Formalism.MainNotions.G.LatInst (I.rec7 l Z)} {Kc : Formalism.MainNotions.G.Consts} {Yd : DivX (I.rec7 l Z)} {cX : ExtraC} {ex : Extra (I.rec7 l Z) L hT Gi Gl Kc Yd cX} (W : _root_.GlobalTheory.MiS.RealPackAlt ex), _root_.GlobalTheory.Fam.AllFamilyConditions W → ∀ (u : B.Word) (a : _root_.GlobalTheory.Fam.GeometricFamily W u), a.Is → a.True → ∀ row col, (a.fam row col).c.Is → ∀ κ ∈ GfC ((I.rec7 l Z).sp.X 0), ∀ y : Formalism.UG.UPts (Formalism.L2.Forms.sigD (I.rec7 l Z)) (Formalism.L2.Forms.gramN (I.rec7 l Z) 0 (Nat.zero_le _)) (FiniteAdeleRing (𝓞 (I.rec7 l Z).host.F) (I.rec7 l Z).host.F), GlobalTheory.AdForm.finM ((I.rec7 l Z).sp.X 0) (Formalism.L2.Forms.rankN (I.rec7 l Z) 0 (Nat.zero_le _)) κ = y.1.1 → _root_.GlobalTheory.FamTrace.InLevelGroup a κ → ∀ v : HeightOneSpectrum (𝓞 (I.rec7 l Z).host.F), v ∈ Formalism.L2.Forms.badG (I.rec7 l Z) → Formalism.UG.bc (Formalism.UG.prV (E
        (declaration spans 20 lines)
```
   - **Repair**: Fixed to `GlobalTheory.FamTrace.AtG.mem_Uloc_badG_alt`.

7. **`L36(iii)` proof**: Completely misstated `(PL12)` (`TopSph`) as invariance outside $Q(\mathfrak w)$ and typedness at $Q(\mathfrak w)$, invoking unramifiedness at $P_G$. In Lean, `top_lev_alt` proves right-invariance under `InK f.c.T v.NT (· ∈ v.tP)` using disjointness of $P_T$ from $P_G$ and $Q(s)$:
```lean
[theorem] GlobalTheory.RowLevel.top_lev_alt  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/OffLev.lean:29-38, dom=1)
    29| theorem top_lev_alt : ∀ (D : D7) (L : SizeData₂ D) (hT : GatTies D) (Gi : Formalism.MainNotions.G.Inst D L) (Gl : Formalism.MainNotions.G.LatInst D) (Kc : Formalism.MainNotions.G.Consts) (Yd : DivX D) (cX : ExtraC) (ex : Extra D L hT Gi Gl Kc Yd cX) (W : _root_.GlobalTheory.MiS.RealPackAlt ex) (u : D.what₂.Word) (f : _root_.GlobalTheory.Fam.FamilyCharacter W u), _root_.GlobalTheory.Fam.PackageHypotheses W → f.RowOK → ∀ v : VCom f.c, v.Is → _root_.GlobalTheory.Fam.CommutingVectorTie f v → ∀ (n : ℕ) (G : Fin n → GLoc v) (pl : Fin n ≃ (_root_.GlobalTheory.Fam.pk_z W).Pg), GPin G → _root_.GlobalTheory.Fam.LocalGroupReading f G pl → ∀ t (w : VTup (f.t t)) (F : GlobalTheory.QPl.QFam v (f.t t)), (f.t t).Is → F.Pins w → _root_.GlobalTheory.Fam.QLevAlt f F → (∀ i, (G i).Chars (f.t t)) → ∀ κ, GlobalTheory.FinPl.InK f.c.T v.NT (· ∈ v.tP) κ → f.g.bT⁻¹ * κ * f.g.bT ∈ levS _ (_root_.GlobalTheory.Fam.pk_z W).βX (datXP (_root_.GlobalTheory.Fam.pk_z W) (_root_.GlobalTheory.Fam.complexLevelStructure W) t) ∧ levChi _ (_root_.GlobalTheory.Fam.pk_z W).βX (datXP (_root_.GlobalTheory.Fam.pk_z W) (_root_.GlobalTheory.Fam.complexLevelStructure W) t) (f.g.bT⁻¹ * κ * f.g.bT) = 1 := by
    30|   intro D L hT Gi Gl Kc Yd cX ex W u f hP hR v hv hV n G pl hGP hGR t w F ht hFP hQL hch κ hκ
    31|   have hlev := W.Q.charW.base.lev
    32|   refine conj_mem_off hlev.βX hv.sdT _ ?_ (hV.bT.1 ▸ hv.bT) (fun p _ => hV.bT.2 ▸ hV.movesT _) hκ
    33|   rintro PP (h | h) ho
    34|   · exact Finset.disjoint_left.1 hv.disj ((hV.gP _).2 ⟨PP, h, rfl⟩) ho
    35|   · have h1 := (hV.tP _).1 ho
    36|     refine (hlev.Q_off t PP h).2 u ?_
    37|     have h2 : algebraMap (𝓞 D.host.F) (𝓞 D.host.E) (((D.mem u).A.T : ℕ) : 𝓞 D.host.F) ∈ PP.asIdeal := h1
    38|     rwa [map_natCast] at h2
```
   - **Repair**: Rewrote `(iii)` matching `top_lev_alt`.

8. **`L41(iv)` proof**: **Sign error** in local intertwining constant: wrote $|\F_{\mathcal K}|^{(\rk X_j - \rk X_{j+1})/2}$ instead of $|\F_{\mathcal K}|^{(\rk X_{j+1} - \rk X_j)/2}$ (in `liftExact`, `n = Fin (X (j+1)).rank` and `n' = Fin (X j).rank`):
```lean
Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SplitLiftExactConstantProof.lean: 168 lines; showing 144-162
   144|   have hR : ((resCard k : ℝ) ^ (((Fintype.card n : ℝ) - Fintype.card n') / 2)) * ((resCard k : ℝ) ^ (-(T.rank : ℝ) / 2)) *
   145|       ((resCard k : ℝ) ^ ((S.rank : ℝ) / 2)) = 1 := by
   146|     rw [← Real.rpow_add hQ, ← Real.rpow_add hQ, hnT, hnS]
   147|     convert Real.rpow_zero (resCard k : ℝ) using 2
   148|     ring
   149|   have hR' : (((resCard k : ℝ) ^ (((Fintype.card n : ℝ) - Fintype.card n') / 2) : ℝ) : ℂ) *
   150|       (((resCard k : ℝ) ^ (-(T.rank : ℝ) / 2) : ℝ) : ℂ) * (((resCard k : ℝ) ^ ((S.rank : ℝ) / 2) : ℝ) : ℂ) = 1 := by
   151|     exact_mod_cast hR
   152|   have eS := chrPow_mul_neg χS (p.idele q.unit) (-1)
   153|   have eT := chrPow_mul_neg χT (p.idele q.unit) 1
   154|   simp only [neg_neg] at eS ⊢
   155|   have hCc : ((((resCard k : ℝ) ^ (((Fintype.card n : ℝ) - Fintype.card n') / 2) : ℝ) : ℂ) *
   156|       chrPow χS (p.idele q.unit) (-1) * chrPow χT (p.idele q.unit) 1) * c = 1 := by
   157|     rw [hc, hlSq, hlTq]
   158|     linear_combination (chrPow χS (p.idele q.unit) (-1) * chrPow χS (p.idele q.unit) 1 *
   159|       (chrPow χT (p.idele q.unit) 1 * chrPow χT (p.idele q.unit) (-1))) * hR' +
   160|       (chrPow χT (p.idele q.unit) 1 * chrPow χT (p.idele q.unit) (-1)) * eS + eT
   161|   rw [← hφTQ]
   162|   unfold sOp
```
   - **Repair**: Fixed exponent sign to $(\rk X_{j+1} - \rk X_j)/2$.

9. **`L42` proof (Step 1)**: **Wrong formula** for $c_S(\mathsf o, i)$ (wrote $\prod_{r<i} c_L(2r)c_L(2r+1)$ instead of $\prod_{r<i}\prod_{l<2r} c_L(l)$) and **backwards induction step** (tried to push $S_{2i}$ forward past $K_{2i}, K_{2i+1}$ instead of pulling it back past $\operatorname{col}_{2i}$ via `MoveZero.stepB` and then propagating through $K_{2i}, K_{2i+1}$ via `MoveZero.stepK` with no extra factor):
```lean
Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawKernelChainLevelPrimeOperatorToStepZero.lean: 187 lines; showing 139-173
   139| theorem stepC (o : TDat c k ι) (t : Tup c) (ε : ℕ → ι → 𝓀[k]ˣ) (S₀ : (ι → 𝓀[k]ˣ) → t.Col 0 → t.Col 0)
   140|     (hI : t.Is) (hK : t.KBack) (hL : LiftS o t) (hR : ReadS o t ε S₀) :
   141|     ∀ i, 2 * i ≤ D.R.m → ∀ ψ ∈ t.Ram 0, t.up i ψ ∈ t.Ram (2 * i) ∧
   142|       ∀ α y, t.rd (2 * i) α (t.up i ψ) y = o.cS i • t.rd (2 * i) α (t.col (2 * i) (iterS S₀ ε i ψ)) y := by
   143|   intro i
   144|   induction i with
   145|   | zero =>
   146|     intro _ ψ hψ
   147|     refine ⟨hψ, fun α y => ?_⟩
   148|     simp only [TDat.cS, Finset.range_zero, Finset.prod_empty, one_smul]
   149|     rfl
   150|   | succ i ih =>
   151|     intro hi ψ hψ
   152|     obtain ⟨hu, hr⟩ := ih (by omega) ψ hψ
   153|     have hφ := iterS_mem o t ε S₀ hR i ψ hψ
   154|     have hS := hI.stabS (2 * i) (by omega) _ hu
   155|     have hw := col_mem t hI (2 * i) (by omega) _ (hR.S₀ (ε (2 * i)) _ hφ).1
   156|     have hv := col_mem t hI (2 * i) (by omega) _ hφ
   157|     have h0 : ∀ α y, t.rd (2 * i) α (t.S (2 * i) (t.up i ψ)) y =
   158|         (o.cS i * ∏ l ∈ Finset.range (2 * i), o.cL l) •
   159|           t.rd (2 * i) α (t.col (2 * i) (S₀ (ε (2 * i)) (iterS S₀ ε i ψ))) y := by
   160|       intro α y
   161|       rw [hR.S (2 * i) (by omega) _ hu α y, hr α y, S_smul, mul_smul]
   162|       congr 1
   163|       exact stepB o t ε S₀ hI hK hL hR (ε (2 * i)) (2 * i) (by omega) _ hφ α y
   164|     have h1 := stepK t hK (j := 2 * i) (by omega) hS hw _ h0
   165|     have hlt1 : 2 * i < D.R.m := by omega
   166|     have hlt2 : 2 * i + 1 < D.R.m := by omega
   167|     have h2 := stepK t hK (j := 2 * i + 1) hlt2 (hI.stabK (2 * i) hlt1 _ hS) (hI.stabK (2 * i) hlt1 _ hw) _ h1
   168|     refine ⟨hI.stabK (2 * i + 1) hlt2 _ (hI.stabK (2 * i) hlt1 _ hS), fun α y => ?_⟩
   169|     have hc : o.cS (i + 1) = o.cS i * ∏ l ∈ Finset.range (2 * i), o.cL l := by
   170|       simp only [TDat.cS, Finset.prod_range_succ]
   171|     rw [hc]
   172|     exact h2 α y
   173|
```
   - **Repair**: Rewrote Step 1 faithfully following `MoveZero.stepK`, `MoveZero.stepB`, and `MoveZero.stepC`.

### Minors (5 — all repaired)
1. `L29` Step 1 omitted the third clause of `flatVac` (extension by zero at the top Jacobi step, used in Step 3).
2. `L35` Step 3 wrote `embX(1, g_i)` instead of `diag(g_i, 1)` and raw dot-notation `Q_{0,i}.ker`.
3. `L37` Step 2 misplaced `self_dual_frame_vacuum_step_alt` (actually used in Step 1) and omitted `GVecAt.datum_mid_alt`.
4. `L40(i)` included the extraneous converse pullback `subY_eq_sum_averages` (which belongs to `L41(ii)`, not `kerX_of_clsPinD`).
5. Closer's `closure.md` omitted `L8led`, `L9led`, `L12led`, `L14led`, `L15led` from `## CHANGED OR ADDED RESULTS`.

---

## LEDGER REMARKS

- Before Pass 3: **7** Ledger remarks (`L8led`, `L9led`, `L12led`, `L13led`, `L14led`, `L15led`, `Ledger`).
- After closer's Pass 3: **2** Ledger remarks (`L13led`, `Ledger`), with 5 converted to `[Formal sources]`.
- After Referee 3 repair: **6** Ledger remarks:
  - **Closed (1)**: `res:P6.S6.R42.L14led` — genuinely proved in `L35` (every leaf `dom <= 19`, broken `\LeanRef` repaired).
  - **Open (6)**:
    - `res:P6.S6.R42.L8led` (restored `[Ledger]`: ~450 decls in `L25`/`L26`),
    - `res:P6.S6.R42.L9led` (restored `[Ledger]`: ~400 decls in `L27`/`L28`),
    - `res:P6.S6.R42.L12led` (restored `[Ledger]`: ~650 decls in `L29`–`L32`),
    - `res:P6.S6.R42.L13led` (kept `[Ledger]`: ~2,600 decls in `L13`/`L33`/`L34`),
    - `res:P6.S6.R42.L15led` (restored `[Ledger]`: ~750 decls in `L37`/`L39`/`L40`/`L42`),
    - `res:P6.S6.R42.Ledger` (updated overall status matching the 5 open sub-ledgers and closed `L14led`).
- Cross-file label integrity: all labels (`L8led`, `L9led`, `L12led`, `L13led`, `L14led`, `L15led`, `Ledger`) are preserved; every `\cref` resolves in `P6_S6_e.tex` or `label_index.tsv`; every `\LeanRef` (325 distinct) and `\Lean` name (317 distinct) exists in the Lean archive.

---

## CHANGED OR ADDED RESULTS

All 31 labels changed or added across Pass 3 + Referee 3 (including the 5 remark labels omitted by closer from `closure.md`, plus `Ledger`):
- `res:P6.S6.R42.L24` (added, definition)
- `res:P6.S6.R42.L25` (added, lemma)
- `res:P6.S6.R42.L26` (added, lemma)
- `res:P6.S6.R42.L8` (proof updated in Pass 3, lemma)
- `res:P6.S6.R42.L8led` (changed, remark — restored to `[Ledger]` by Referee 3)
- `res:P6.S6.R42.L27` (added, lemma)
- `res:P6.S6.R42.L28` (added, lemma)
- `res:P6.S6.R42.L9` (proof updated in Pass 3, lemma)
- `res:P6.S6.R42.L9led` (changed, remark — restored to `[Ledger]` by Referee 3)
- `res:P6.S6.R42.L29` (added, lemma)
- `res:P6.S6.R42.L30` (added, lemma)
- `res:P6.S6.R42.L31` (added, lemma)
- `res:P6.S6.R42.L32` (added, lemma)
- `res:P6.S6.R42.L12` (proof updated in Pass 3, lemma)
- `res:P6.S6.R42.L12led` (changed, remark — restored to `[Ledger]` by Referee 3)
- `res:P6.S6.R42.L33` (added, lemma)
- `res:P6.S6.R42.L34` (added, lemma)
- `res:P6.S6.R42.L13` (proof updated in Pass 3, lemma)
- `res:P6.S6.R42.L35` (added, lemma)
- `res:P6.S6.R42.L14` (proof updated in Pass 3, lemma)
- `res:P6.S6.R42.L14led` (changed, remark — verified closed `[Formal sources]`)
- `res:P6.S6.R42.L36` (added, lemma)
- `res:P6.S6.R42.L37` (added, lemma)
- `res:P6.S6.R42.L38` (added, definition)
- `res:P6.S6.R42.L39` (added, lemma)
- `res:P6.S6.R42.L40` (added, lemma)
- `res:P6.S6.R42.L41` (added, lemma)
- `res:P6.S6.R42.L42` (added, lemma)
- `res:P6.S6.R42.L15` (proof updated in Pass 3, lemma)
- `res:P6.S6.R42.L15led` (changed, remark — restored to `[Ledger]` by Referee 3)
- `res:P6.S6.R42.Ledger` (changed, remark — updated by Pass 3 and Referee 3)

---

## CHANGED BY THE REFEREE

Labels whose statements, proofs, or remarks were edited in `paper/tex/sections/P6_S6_e.tex` by Referee 3 (22 labels, plus the subsection intro paragraph):
- `res:P6.S6.R42.L24` (statement repaired)
- `res:P6.S6.R42.L25` (preceding "matches" definition repaired; proof Steps 1, 3, 4 repaired)
- `res:P6.S6.R42.L26` (proof pointers to `L8led` added)
- `res:P6.S6.R42.L8led` (restored to `[Ledger]`)
- `res:P6.S6.R42.L27` (statement `(b)` repaired; proof `(a)` `vacT_twist` repaired)
- `res:P6.S6.R42.L28` (statement repaired; proof Step 3 gap filled)
- `res:P6.S6.R42.L9led` (restored to `[Ledger]`)
- `res:P6.S6.R42.L29` (statement clarified; proof Step 1 `ext0` clause added)
- `res:P6.S6.R42.L30` (proof `(PL3)` statement and Step 3 Case 2 ramification-vanishing repaired)
- `res:P6.S6.R42.L31` (proof pointer to `L12led` added)
- `res:P6.S6.R42.L32` (proof Case 1(d) dichotomy and Case 2 `lastSeeSawDatumAtSplitPlaces_proof` repaired)
- `res:P6.S6.R42.L12led` (restored to `[Ledger]`)
- `res:P6.S6.R42.L35` (broken `\LeanRef` `AtG.mem_Uloc_badG_alt` and Step 3 matrix/notation fixed)
- `res:P6.S6.R42.L36` (statement `offP` fixed; proof `(iii)` `top_lev_alt` repaired)
- `res:P6.S6.R42.L37` (statement unfolded; proof Step 1/2 `self_dual_frame_vacuum_step_alt` and `datum_mid_alt` fixed)
- `res:P6.S6.R42.L38` (statement rewritten cleanly in pure mathematics with archimedean double-coset factors and totality conventions)
- `res:P6.S6.R42.L39` (proof notation aligned with `L38` and `L15led` pointers added)
- `res:P6.S6.R42.L40` (proof notation aligned with `L38`, extraneous converse pullback removed from `(i)`, `L15led` pointers added)
- `res:P6.S6.R42.L41` (statement `(i),(iv)` repaired; proof `(ii)` completed and `(iv)` exponent sign error repaired)
- `res:P6.S6.R42.L42` (proof Step 1 `c_S` formula and `stepK`/`stepB`/`stepC` induction completely repaired; Step 2 `L15led` pointer added)
- `res:P6.S6.R42.L15led` (restored to `[Ledger]`)
- `res:P6.S6.R42.Ledger` (updated to accurately reflect the 5 open sub-ledgers and closed `L14led`)

---

## REQUESTS TO OTHER FILES

- `P16_S13_a.tex` and `P16_S15.tex` (generated summary tables): all existing labels (`res:P6.S6.R42.L8led`, `L9led`, `L12led`, `L13led`, `L14led`, `L15led`, `Ledger`) were preserved intact; when `P16_S15.tex` is regenerated, `res:P6.S6.R42.L14led` should be dropped from the open-ledger table and the open counts for `L8led`, `L9led`, `L12led`, `L13led`, `L15led`, `Ledger` updated accordingly.
- No edits needed in any other mathematical section file.
