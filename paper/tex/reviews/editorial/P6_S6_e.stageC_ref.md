# Stage C Independent Blind-Unfolding Referee Report: `P6_S6_e`

Blind Lean unfolding notes written BEFORE reading `P6_S6_e.tex`, `P6_S6_e.stageC.md`, or `P6_S6_e.evidence.md`:
`E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageC_P6_S6_e/blind_lean_notes.md`.

## INTEGRITY & STAGE C DIFF CHECK

- Mechanical diff check (`before_stageC/P6_S6_e.tex` vs current `sections/P6_S6_e.tex`): **0** deleted non-Ledger labels, **0** lost `\Origin` lines (43/43), **0** lost `\Lean` lines (43/43).
- Stage C's edits were citation-only cross-reference updates: adding `(\cref{res:P6.S6.R44.L1}(a),~(b))` in `res:P6.S6.R42.L1`(h)(W1), updating the scope sentence in `res:P6.S6.R42.L1r`, and sharpening `res:P6.S6.R42.Ledger`.
- Independent verification of Stage C's `ALREADY_SATISFIED` disposition for `NEEDS_WRITER.md` lines 63–64 against `P6_S6_g.tex` confirms that `res:P6.S6.R44.L1`(a) unfolds all 7 fields `(B1)`–`(B7)` of `GlobalTheory.MiTop.BottomHypotheses` (with `(B1)` unfolding all 5 conjuncts of `GlobalTheory.MiS.HypothesisAtPackage`), `res:P6.S6.R44.L1`(b) unfolds all 3 clauses `(L1)`–`(L3)` of `GlobalTheory.MiS.LevelHypothesis`, `res:P6.S6.R44.L1`(c) unfolds `columnOfCoordinates`, `ColumnCoordinateCondition`, `IsColumnForm`, `IsPairing'`, `IsShiftOperator`, `PairingFormCondition`, and `BottomRelation`, and `res:P6.S6.R44.L9` proves `GlobalTheory.MiTop.botRel_of_pin_of_mem_center`.
- All 49 Lean declarations on the `\Lean` line of `res:P6.S6.R42.L1` were verified via `rhq.py sig` (**0 missing**).

## STATEMENT AUDIT

Summary (verdicts describe the writer's text BEFORE referee repairs):
- Audited: **2** (`res:P6.S6.R42.L1`, `res:P6.S6.R42.L1r`)
- `EXACT`: **1** (`res:P6.S6.R42.L1r`)
- `DEVIATION`: **0**
- `WRONG`: **1** (`res:P6.S6.R42.L1` — 3 pre-existing mathematical errors + secondary deviations, all repaired in place; Stage C's added pointer `(\cref{res:P6.S6.R44.L1}(a),~(b))` itself was exact)
- `NOT CHECKED`: **0**
- Blockers: **0** | Majors: **3** (all in `res:P6.S6.R42.L1`, all repaired in place)

### 1. `res:P6.S6.R42.L1` (construction, lines 56–284) — Pre-repair verdict: **`WRONG`** (REPAIRED)

While Stage C's added pointer `(\cref{res:P6.S6.R44.L1}(a),~(b))` in `(h)(W1)` is accurate, blind field-by-field unfolding of the 49 declarations on `\Lean` caught **3 major mathematical errors** and **3 secondary deviations/typos** in the pre-existing text of `res:P6.S6.R42.L1`:

1. **[MAJOR — inverted group action in `(d')(R1)`, `GlobalTheory.Core.Rk.Top.IsJ.eqv`]:**
   - Lean (`TopFormula.lean:29-31`, `IsLocBasis.lean:37-38`) defines `IsTr g y y' := ∀ τ, y'.1 τ = g τ * y.1 τ` and requires `IsTr (Function.update (fun _ => 1) τ (g.reindex ...)) y' y → j (PiTensorProduct.tprod ℂ (Function.update v τ w)) y = j (PiTensorProduct.tprod ℂ v) y'`, where `(w : M.H τ) = M.rep τ g (v τ)`. Because `y'` is the *first* frame argument of `IsTr`, this means $y_\tau = g\,y'_\tau$ (equivalently $y'_\tau = g^{-1}y_\tau$, i.e., $y$ is the translate of $y'$ by $g$ at $\tau$), giving the left action $\mathsf j(g\cdot v)(y) = \mathsf j(v)(g^{-1}y)$.
   - The printed text stated "$y'$ is the translate of $y$ by $g$ at $\tau$", inverting the action into an anti-homomorphism.
   - **Repaired in place:** Changed to "$y$ is the translate of $y'$ by $g$ at $\tau$ (i.e.\ $y_\tau=g\,y'_\tau$ and $y_{\tau'}=y'_{\tau'}$ for $\tau'\ne\tau$)".

2. **[MAJOR — omitted trivial-archimedean condition $h\in\U(X')(\A)_f$ in `ReadsG` and `LevG`, `(d')` & `(d')(R3)`, plus misnomer in `(b)`]:**
   - Lean (`TopFormula.lean:17-19`, `NotBadPrimeBase.lean:221-228`, `TiedTwPGen.lean:22-26`) defines `HasMat h y := h ∈ GfC D.sp.X' ∧ ∀ i j, (Formalism.UG.bc (Lev.swapAE D) (finHom D.sp.X' h)).1 i j = y.1 (finCongr (rankP D) i) (finCongr (rankP D) j)`. Both `ReadsG` (`∀ c v h, HasMat h (K.y c).1 → ...`) and `LevG` (`∀ h, x⁻¹ * h * x ∈ J ↔ ∃ κ : K.lev.U, HasMat h κ.1`) require `h ∈ GfC D.sp.X'`, i.e., $h\in\U(X')(\A)_f$. Moreover, in `ClassesAtPrimes`, `K.lev` (level group and character) belongs to the member as a whole (not per class `c`), and `K.y c` is a finite-adelic matrix representative (`UPts ... (FiniteAdeleRing ...)`), not an archimedean frame.
   - Omitting $h\in\U(X')(\A)_f$ made the universal quantifier in `ReadsG` false whenever $h_\infty\ne 1$ and made the "if" direction of the biconditional in `(R3)` (`LevG`) false for any $h=(h_\infty,1)$ with $h_\infty\ne 1$.
   - **Repaired in place:** Restored $h\in\U(X')(\A)_f$ and "finite-adelic matrix" in `(d')` (`ReadsG`), `(d')(R3)` (`LevG`), and the matching auxiliary line in the note after `res:P6.S6.R42.L5`; clarified in `(b)` that the level group/character belongs to the member and `K.y c` is a finite-adelic matrix representative of $c$.

3. **[MAJOR — wrong character identified in `(h)(W5)`, `GlobalTheory.Fam.LevelCondition'`]:**
   - Lean (`FamilyConstants.lean:70-71`) defines `LevelCondition' W := IsTypePlaces (pk_z W).Pg ∧ (∀ PP, PP ∈ (pk_z W).Pg ↔ PP ∈ (B.primes X).vGs) ∧ ∀ t, (pk_z W).xiH t = I.xi (W.P.I.tup t)`. Here `xiH : T → HChar D.host.E` (`LevCh`) is the twist Hecke character of $s$ in the real datum, NOT the level character `chi` at $P_g$.
   - The printed text stated "and the level characters agree with the twist characters", misidentifying `xiH` as the level characters.
   - **Repaired in place:** Changed to "and for every twist $s\in\mathfrak T$ the twist Hecke character of the real datum equals the Hecke character of the template at $\mu(s)$".

4. **[Minor / secondary deviations repaired in place]:**
   - `(h)(W1)`: `PackageHypotheses.ex` (`RealDat.ExAt`, `LinksW.lean:106-138`) asserts existence of all 8 families of chain intertwiners and theta-lift maps (`ItY`, `ItX`, `ioY`, `ioX`, `Th`, `ioP`, `thF`, `thG`), clarified as "existence of the chain intertwiners and theta-lift maps of the real datum (existence at the base)"; `PackageHypotheses.hTop` (`TrueW.lean:30-31`) uses `datXt t` (trivial `LevelP.triv`), clarified as "the principal level type of $s$ on $X'$, i.e.\ with trivial level-$P$ structure" (distinguishing it from `datXP` with `complexLevelStructure W` in `(R3)` and matching `L6` step (i)).
   - `(h)(W2)`: `ValidRealPackage.std` (`Nonempty (I.StdC l Z W.R.T.cols)`) states that the columns of $\mathsf W$ are standard for the template (not merely that standard column choices exist); repaired.
   - `(c)` and `(d)`: `Geo` carries measures $\mu_f,\mu_T,\rho_J,\rho_B$ whose Haar property, $\kappa_j>0$, and level-volume scaling against `R.νY`, `R.νX` belong to `GeoMeas` (`RowOK.meas`, `NotBadPrimeBase.lean:170-177`); repaired.
   - Fixed 4 doubled `\mathfrak \mathfrak c(\mathsf f)` LaTeX typos inside `L1`.

All other clauses of `res:P6.S6.R42.L1`—`(a1)`–`(a5)`, `(d)` (`FamilyCharacter`, `c`, `t`, `ColOK`, `tailCoefficient` with `0` totality convention, `col0_alt`, `descentToLevelZero`, `per`, `col`, `up`, `dn`, `cTop`, `cBot`), `(e)` (`SBes`, `Framed` with $0^{-1}:=0$ convention, `BottomData`, `BottomData.per`, `BottomData.Pin` (P1)–(P5)), `(e')` (`PlacedConditions`), `(f)` (`(LV)`, `(LT)`, `(LD)`, `(LS)`, `(LC)`, `(FR)` with zero-denominator equivalence note), `(g)` (`UnitRatio`), `(W3)`, `(W4)`, `(W6)`, and `(O)` (`OntoAll`)—match Lean field for field.

### 2. `res:P6.S6.R42.L1r` (remark, lines 286–294) — Pre-repair verdict: **`EXACT`**

Every claim matches the paper and Lean: `R43a, R43b, R43g` define the Bessel setting, column spaces and split Bessel data; `R44.L1`(a),~(b) define `BottomHypotheses` (with `HypothesisAtPackage`) and `LevelHypothesis`; `1 ≤ B.R.rS` is a separate hypothesis of `GlobalTheory.MiTop.famAllQ_of_allTrue_alt` beside `AllFamilyConditions W`. For explicitness, added `(c)` and `(d')` (implicitly referenced through `(d)`) to the list of subclauses used in the conclusion of `res:P6.S6.R42`.

### Verbatim `rhq.py` Evidence

```lean
[structure] GlobalTheory.MiS.RealPackAlt  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RealPack.lean:22-33, dom=1)
    22| structure RealPackAlt (ex : Extra D L hT Gi Gl Kc Yd cX) where
    23|   R : _root_.Formalism.L2.RecTAlt ex
    24|   S : _root_.Formalism.L2.SG.SpectralTiesReal.STiesRAlt R
    25|   P : RowSideFamily ex
    26|   Dcf : ∀ Zs : DefSub P.A3.fam3.amb3, DefCols (P.A3.side3 P.Ps P.ψs Zs)
    27|   Spf : ∀ Zs : DefSub P.A3.fam3.amb3, SPer (Dcf Zs)
    28|   Zscf : DefSub P.A3.fam3.amb3 → IndefScale P.A3.fam3.base3
    29|   Ks : Type
    30|   [fKs : Field Ks]
    31|   [nKs : NumberField Ks]
    32|   [aKs : Algebra Ks D.what₂.LL]
    33|   Q : _root_.Formalism.IndefR.IndefiniteRealisation R P Dcf Spf Zscf S Ks

[def] GlobalTheory.Core.Rk.Top.HasMat  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/TopFormula.lean:17-20, dom=1)
    17| def HasMat (h : GA D D.sp.X')
    18|     (y : GL (Fin (D.R.N D.R.m - 1)) (D.host.E ⊗[D.host.F] FiniteAdeleRing (𝓞 D.host.F) D.host.F)) : Prop :=
    19|   h ∈ GfC D.sp.X' ∧ ∀ i j, (Formalism.UG.bc (Lev.swapAE D) (finHom D.sp.X' h)).1 i j = y.1 (finCongr (rankP D) i) (finCongr (rankP D) j)

[def] Formalism.L2.Forms.IsTr  (Formalism/LocalToGlobal/HermitianForms/IsLocBasis.lean:37-39, dom=1)
    37| def IsTr {G : ι → Matrix (Fin n) (Fin n) ℂ} (g : ι → Matrix (Fin n) (Fin n) ℂ) (y y' : Frames G) : Prop :=
    38|   ∀ τ, y'.1 τ = g τ * y.1 τ

[structure] GlobalTheory.Core.Rk.Top.IsJ  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/TopFormula.lean:26-32, dom=1)
    26| structure IsJ (u : D.what₂.Word) {S : D.what₂.Tau → SPar} (M : DSModel D.sp.X' S) (j : SmT M →ₗ[ℂ] (FrP D → ℂ)) : Prop where
    27|   inj : Function.Injective j
    28|   range : LinearMap.range j = ValC (gramC (gramP D) (embT D)) (sgT u)
    29|   eqv : ∀ τ, ∀ g ∈ Formalism.QuantumDeterminants.UH (gramAt D D.sp.X' τ), ∀ (v : M.Vec) (w : M.sm τ), (w : M.H τ) = M.rep τ g (v τ) →
    30|     ∀ y y' : FrP D, IsTr (Function.update (fun _ => 1) τ (g.reindex (finCongr (rankP D)) (finCongr (rankP D)))) y' y →
    31|       j (PiTensorProduct.tprod ℂ (Function.update v τ w)) y = j (PiTensorProduct.tprod ℂ v) y'

[def] GlobalTheory.Fam.LevG  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/NotBadPrimeBase.lean:221-224, dom=1)
   221| def LevG (x : GA D D.sp.X') (J : Set (GA D D.sp.X')) (χ : GA D D.sp.X' → ℂ) : Prop :=
   222|   (∀ h, x⁻¹ * h * x ∈ J ↔ ∃ κ : K.lev.U, GlobalTheory.Core.Rk.Top.HasMat h κ.1) ∧
   223|     ∀ h (κ : K.lev.U), GlobalTheory.Core.Rk.Top.HasMat h κ.1 → χ (x⁻¹ * h * x) = star ((K.lev.chi κ : ℂˣ) : ℂ)

[def] GlobalTheory.Fam.ReadsG  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/NotBadPrimeBase.lean:225-229, dom=1)
   225| def ReadsG {S : D.what₂.Tau → SPar} {MX : DSModel D.sp.X' S} (eW : Pm.Wrow ≃ₗ[ℂ] (M.clsP → FrP D → ℂ))
   226|     (j : SmT MX →ₗ[ℂ] (FrP D → ℂ)) (x : GA D D.sp.X') (G : Pm.Mt) (f : SmT MX →ₗ[ℂ] (GA D D.sp.X' → ℂ)) : Prop :=
   227|   ∀ (c : M.clsP) (v : SmT MX) (h : GA D D.sp.X'), GlobalTheory.Core.Rk.Top.HasMat h (K.y c).1 →
   228|     f v (h * x) = (Nat.card (M.stabilizer₂ c) : ℂ) * Pm.period (eW.symm (Pi.single c (j v))) G

[structure] GlobalTheory.Fam.PackageHypotheses  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TrueW.lean:26-36, dom=1)
    26| structure PackageHypotheses : Prop where
    27|   bot : _root_.GlobalTheory.MiTop.BottomHypotheses W
    28|   lev : _root_.GlobalTheory.MiS.LevelHypothesis W
    29|   ex : (_root_.GlobalTheory.Fam.pk_z W).ExAt
    30|   hTop : ∀ t, LinearMap.range ((_root_.GlobalTheory.Fam.pk_z W).cX.toMap (_root_.GlobalTheory.Fam.pk_z W).prX ∘ₗ ((_root_.GlobalTheory.Fam.pk_z W).HX t).e) =
    31|     MultT (_root_.GlobalTheory.Fam.pk_z W).θ (_root_.GlobalTheory.Fam.pk_z W).MX (levS _ (_root_.GlobalTheory.Fam.pk_z W).βX ((_root_.GlobalTheory.Fam.pk_z W).datXt t)) (levChi _ (_root_.GlobalTheory.Fam.pk_z W).βX ((_root_.GlobalTheory.Fam.pk_z W).datXt t))
    32|   gap : GlobalTheory.IndefiniteRowSideFullHecke.ThetaSourceAction.NodeGap D
    33|   fin : Finite W.P.T
    34|   sel : ∀ PP PP', _root_.GlobalTheory.Fam.QAllAlt W PP → _root_.GlobalTheory.Fam.QAllAlt W PP' → PP.under (𝓞 D.host.F) = PP'.under (𝓞 D.host.F) → PP = PP'
    35|   aa : ∀ PP : Pl D.host.E, (_root_.GlobalTheory.Fam.QAllAlt W PP ∨ PP ∈ (_root_.GlobalTheory.Fam.pk_z W).Pg ∨ ∃ u, (((D.mem u).A.T : ℕ) : 𝓞 D.host.E) ∈ PP.asIdeal) →
    36|     ((Ideal.absNorm D.host.ccK : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal

[def] GlobalTheory.Fam.LevelCondition'  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FamilyConstants.lean:70-71, dom=1)
    70| def LevelCondition' (W : _root_.GlobalTheory.MiS.RealPackAlt ex) : Prop :=
    71|   GlobalTheory.Core.Mi.IsTypePlaces (_root_.GlobalTheory.Fam.pk_z W).Pg ∧ (∀ PP, PP ∈ (_root_.GlobalTheory.Fam.pk_z W).Pg ↔ PP ∈ (B.primes X).vGs) ∧ ∀ t, (_root_.GlobalTheory.Fam.pk_z W).xiH t = I.xi (W.P.I.tup t)

[structure] GlobalTheory.Fam.ValidRealPackage  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TrueW.lean:112-118, dom=2)
   112| structure ValidRealPackage (W : _root_.GlobalTheory.MiS.RealPackAlt ex) : Prop where
   113|   ok : I.Ok
   114|   pins : Nonempty (TC.Pins B X)
   115|   tw : I.IsTw
   116|   std : Nonempty (I.StdC l Z W.R.T.cols)
   117|   chr : ∀ j : Fin B.R.m, ChrEq ((_root_.GlobalTheory.Fam.pk_z W).mu0 ((j : ℕ) + 1)) (I.C.mu0 j)
   118|   top : _root_.GlobalTheory.Fam.LeadingReadStatement W

[def] Formalism.IndefR.Links.LevCh.datXt  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:433-435, dom=1)
   433| def datXt (t : T) : LevDat D.host.E ℂ D.sp.X'.rank :=
   434|   datY _ D.R.r D.R.t D.R.m r_le_X L.Pg (L.Q t) (LevelP.triv _ _ _) L.chi (L.xiR t) Frm.B

[theorem] GlobalTheory.MiTop.famAllQ_of_allTrue_alt  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FamAllQOfAllTrue.lean:38-54, dom=9658)
    38| theorem famAllQ_of_allTrue_alt : GlobalTheory.Published.CuspRapidDecay → GlobalTheory.Published.DiscreteSeriesCover → GlobalTheory.Published.HarishChandraModules → GlobalTheory.Published.StrongApproxSU → ∀ {B : GlobalTheory.Mem.Base} {X : GlobalTheory.Mem.PreX B.toPre} {I : TC B X} {l : I.Laws} {Z : TC.Later B (I.cols l)} {L : SizeData₂ (I.rec7 l Z)} {hT : GatTies (I.rec7 l Z)} {Gi : Formalism.MainNotions.G.Inst (I.rec7 l Z) L} {Gl : Formalism.MainNotions.G.LatInst (I.rec7 l Z)} {Kc : Formalism.MainNotions.G.Consts} {Yd : DivX (I.rec7 l Z)} {cX : ExtraC} {ex : Extra (I.rec7 l Z) L hT Gi Gl Kc Yd cX} (W : _root_.GlobalTheory.MiS.RealPackAlt ex), _root_.GlobalTheory.Fam.AllFamilyConditions W → 1 ≤ B.R.rS → GlobalTheory.ChainOnto.OntoAll (I.rec7 l Z) → _root_.GlobalTheory.MiTop.FamilyAllConditions W
```

## PROOF REVIEW

Neither `res:P6.S6.R42.L1` (a `construction`) nor `res:P6.S6.R42.L1r` (a `remark`) carries a `\begin{proof}` environment. Stage C also sharpened the citation in `res:P6.S6.R42.Ledger` (without closing or altering any open Ledger remark; 6 open `[Ledger]` remarks remain). The auxiliary note before the proof of `res:P6.S6.R42.L5` was updated to match the repaired finite-adelic phrasing of `(b)` and `(d')`.

Build verification:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_e.tex" --name P6_S6_e_stCref`
- Result: **OK**, **86 pages**, **0** undefined control sequences, **0** multiply defined labels, **0** `Missing character:` lines in `main.log`, **0** non-ASCII characters, pure CRLF (`CRLF=3774, LF_only=0`), **0** unresolved `\cref`/`\ref`/`\eqref` targets.

## CHANGED OR ADDED RESULTS

res:P6.S6.R42.L1
res:P6.S6.R42.L1r
