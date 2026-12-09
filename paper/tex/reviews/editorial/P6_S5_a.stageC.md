## SUMMARY

Stage C audit of the single `NEEDS_WRITER.md` row assigned to `P6_S5_a` (line 49, `[ED6_a]`, originated by `P6_S6_a` Pass 1 on 2 Dec 2026 before Stage A Pass 3 ran on 5--6 Dec 2026).

**Result:** Row 49 is **`ALREADY_SATISFIED`**, verified field-by-field against verbatim `rhq.py` Lean source output and against the Stage A Pass 3 definitions and independent Referee 3 audits of `P6_S4_b.tex`, `P6_S6_a.tex`, `P14_S2_i.tex`, `P11_S5_c.tex`, and `P0_S2_b.tex`, as well as Stage C Batch C1 (`P6_S4_a.stageC.md`, `P6_S6_a.stageC.md`):
- `P6_S4_b.tex` (audited and repaired in `P6_S4_b.referee3.md`) unfolds in full:
  - `res:P6.S4.R05.D1`: class-sum data and family data (`FamIn`, `CSD`), faces (`Face`, 7 fields), auxiliary structures (`CoefA`, `HMod`, `FormsL`), level-and-twist data (`LevCh`, 17 fields) and level envelopes, bridge realisations (`Bridge.FamReal`), and real data (`RealDat`, all 56 additional fields);
  - `res:P6.S4.R05.D2`: standing conditions `(G1)`--`(G7)` (`GlobalTheory.LiftRows.Given` and `GlobalTheory.Hk3.Core`), unfolding all 19 level-and-twist laws (`LevCh.Is`), 5 group laws (`IsGrp`), 8 family laws (`IsFam` with `Bridge.FamTie`), 21 model laws (`IsModels`), 11 chain laws (`IsChain`), 7 theta-pair laws (`IsThP`), parameter choices (`ParameterChoice'`, citing `res:P0.S2.R04d`), absolute irreducibility (`IsAbsIrrChar`), good types (`GoodTypes`), guard (`FWT.QGuard`/`QHalf`), and the archimedean gap (`lamAt`);
  - `res:P6.S4.R05.D3`: full Weil representations `(W1)`--`(W3)` (`IsWeilFull`, `RealDat.FullP`, `SphInertAtO`, `RealAtO`).
- `P6_S6_a.tex` (audited and repaired in `P6_S6_a.referee3.md` and completed in Stage C Batch C1 `P6_S6_a.stageC.md`) already closed every item of `rem:P6.S6.R08.ledger` and converted `rem:P6.S6.R08.ledger` from `[Ledger]` to a one-sentence non-Ledger `[Note]` remark via `res:P14.S2.R30ba.D1`~(a) (`FamIn`), `res:P11.S5.R07.D1`~(b) (`NTypes.e0`), `res:P6.S6.R08.D1` (`GridData`, `Weil`, `Vol`, `GridChoice`, `ChainVec`, `RealMatch`, `ClassReps`), `res:P6.S6.R08.D2` (`RealDat`, `LevCh`, `Face`, `Bridge.FamTie`, `SumChoice`, `LevCh.Is`, and all six core law groups of `GlobalTheory.Hk3.Core`), `res:P6.S6.R08.D3` (`WeilFull.RealAtO`), `res:P6.S6.R08.D4` (`oddE0`), `res:P6.S6.R08.D5` (`unfTerm` local unfolding model), `res:P6.S6.R08.D6` (`IsSquareConst`), `res:P6.S6.R08.L1` (`RowTest.form_Th`), and `res:P6.S6.R10b.D2` (`GridPre` in `P6_S6_b.tex`).

**Local `\cref` pointer cleanup in `P6_S5_a.tex`:**
1. Updated the prose paragraph *Realisation data* (line 454) to cite `\cref{res:P6.S4.R05.D1}`, `\cref{res:P6.S4.R05.D2}` (including `(G2c)(3), (5)`), `\cref{res:P0.S2.R04d}`, `\cref{res:P14.S2.R30ba.D1}~(a)`, and `\cref{res:P6.S6.R08.D2}~(a)--(c), (e)--(j), (h)(M3), (M5)`.
2. Updated the existing non-Ledger remark `rem:P6S5a.ledgerR05` (line 487), removing the stale sub-item reference `\cref{res:P6.S4.R05.ledger}~(iii)` and pointing directly to `\cref{res:P6.S4.R05.D1,res:P6.S4.R05.D2,res:P6.S4.R05.D3}`, `\cref{res:P0.S2.R04d}`, `\cref{res:P6.S6.R08.D2,res:P6.S6.R08.D3}`, `\cref{res:P14.S2.R30ba.D1}~(a)`, `\cref{res:P11.S5.R07.D1}~(b)`, `\cref{rem:P6.S4.R03.ledger}~(ii)`, `\cref{res:P6.S4.R05.ledger}`, and `\cref{rem:P6.S6.R08.ledger}`.

**Compile verification** (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S5_a.tex" --name P6_S5_a_stC`): `OK`, 38 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character:` lines in `main.log`, `0` non-ASCII bytes, pure CRLF (560/560), `0` overfull boxes in edited lines, `75/76` unique `\cref`/`\eqref` targets resolved locally or in `label_index.tsv` (remaining `1` is the pre-existing equation label `eq:P6S3:closed` in `P6_S3.tex`).

### Verbatim `rhq.py` evidence

```lean
[structure] Formalism.L2.DIV.FamIn  (Formalism/LocalToGlobal/Divisibility/LiftLat.lean:60-92, dom=1)
    60| structure FamIn (K : Type) [Field K] [NumberField K] [StarRing K] (G : Type) [Group G] [Fintype G]
    61|     (Pl0 T : Type) (m : ℕ) where
    62| 
    63|   v0 : InfinitePlace K
    64| 
    65|   μ0 : T
    66| 
    67|   X : Finset (G → K)
    68| 
    69|   r : ℕ
    70| 
    71|   t : ℕ
    72| 
    73|   q : Pl0 → ℕ
    74| 
    75|   muVal : Fin m → T → Pl0 → Kˣ
    76| 
    77|   etaVal : Pl0 → Kˣ
    78| 
    79|   ok : T → Set Pl0
    80| 
    81|   MtildeCSD : T → CSD K
    82| 
    83|   leftGroupActionRight : ∀ τ, Representation K G (MtildeCSD τ).Forms
    84| 
    85|   heckeR : ∀ τ, ok τ × ℕ → Module.End K (MtildeCSD τ).Forms
    86| 
    87|   MtCSD : Fin m → T → CSD K
    88| 
    89|   leftGroupActionLift : ∀ j τ, Representation K G (MtCSD j τ).Forms
    90| 
    91|   heckeL : ∀ j τ, ok τ × ℕ → Module.End K (MtCSD j τ).Forms

[structure] Formalism.IndefR.Links.LevCh  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:388-420, dom=1)
   388| structure LevCh (T : Type) where
   389| 
   390|   C : Formalism.L2.Host.CharFrame D
   391| 
   392|   xiH : T → Formalism.L2.Host.HChar D.host.E
   393| 
   394|   mu0 : ℕ → ((AE D)ˣ →* Circle)
   395| 
   396|   eta : (AE D)ˣ →* Circle
   397| 
   398|   xi : T → ((AE D)ˣ →* Circle)
   399| 
   400|   Pg : Finset (Pl D.host.E)
   401| 
   402|   Q : T → Finset (Pl D.host.E)
   403| 
   404|   chi : ℕ → ∀ PP : Pl D.host.E, (kP PP)ˣ →* ℂˣ
   405| 
   406|   xiR : T → ∀ PP : Pl D.host.E, (kP PP)ˣ →* ℂˣ
   407| 
   408|   ΛY : ∀ j, Submodule (𝓞 D.host.E) (Fin (Yc D j).rank → D.host.E)
   409|   ΛX : Submodule (𝓞 D.host.E) (Fin D.sp.X'.rank → D.host.E)
   410|   ΛV : ∀ i, Submodule (𝓞 D.host.E) (Fin (Vc D i).rank → D.host.E)
   411|   ΛW : ∀ i, Submodule (𝓞 D.host.E) (Fin (Wc D i).rank → D.host.E)
   412| 
   413|   βY : ∀ j, GL (Fin (Yc D j).rank) (EAf D)
   414| 
   415|   βX : GL (Fin D.sp.X'.rank) (EAf D)
   416| 
   417|   βV : ∀ i, GL (Fin (Vc D i).rank) (EAf D)
   418| 
   419|   βW : ∀ i, GL (Fin (Wc D i).rank) (EAf D)

[structure] Formalism.IndefR.Links.LevCh.Is  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:444-466, outside-cone)
   444| structure Is (μ0 : T) : Prop where
   445|   mu0 : ∀ j : Fin D.R.m, ChrEq (L.mu0 ((j : ℕ) + 1)) (L.C.mu0 j)
   446|   eta : ChrEq L.eta L.C.eta
   447|   xi : ∀ t, ChrEq (L.xi t) (L.xiH t)
   448|   xi_inj : Function.Injective L.xiH
   449|   xi_base : L.xiH μ0 = 1
   450|   xi_fin : ∀ t, ∃ n : ℕ, 0 < n ∧ (L.xiH t).OrderDvd n
   451|   xi_triv : ∀ t, (L.xiH t).TrivOn D.host.F
   452|   xi_tame : ∀ t v, (L.xiH t).TameAt v
   453|   Pg : ∀ PP, PP ∈ L.Pg ↔ ∃ k, L.C.P.Div k PP
   454|   Q_pl : ∀ t, IsTwistPlaces D.host.g (L.Q t)
   455|   Q_off : ∀ t, ∀ PP ∈ L.Q t, ((D.host.condN * D.sp.T : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal ∧
   456|     ∀ u : D.what₂.Word, (((D.mem u).A.T : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal
   457|   Q_de : ∀ p ∈ ({D.host.pde, D.host.pde'} : Set ℕ), ∃ 𝔭 : HeightOneSpectrum (𝓞 D.host.K),
   458|     ∀ t, ∀ PP ∈ L.Q t, ((p : ℕ) : 𝓞 D.host.E) ∈ PP.asIdeal → PP.under (𝓞 D.host.K) = 𝔭
   459|   Q_ram : ∀ t PP, ¬ (L.xiH t).UnrAt PP ↔ PP ∈ L.Q t ∨ ∃ PP' ∈ L.Q t, IsConjPl PP' PP
   460|   chi : ∀ (j : Fin D.R.m), ∀ PP ∈ L.Pg, IsRes (L.C.mu0 j) PP (L.chi ((j : ℕ) + 1) PP)⁻¹
   461|   xiR : ∀ t, ∀ PP ∈ L.Q t, IsRes (L.xiH t) PP (L.xiR t PP)
   462|   βY : ∀ j, j < D.R.m → IsSDFrame (Yc D j) (L.βY j) (L.ΛY j) (D.host.g 0 * D.host.g 1)
   463|   βX : IsSDFrame D.sp.X' L.βX L.ΛX 1
   464|   βV : ∀ i, IsSDFrame (Vc D i) (L.βV i) (L.ΛV i) 1
   465|   βW : ∀ i, IsSDFrame (Wc D i) (L.βW i) (L.ΛW i) 1

[structure] Formalism.IndefR.Links.Face  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:480-495, dom=1)
   480| structure Face where
   481| 
   482|   P0 : Subgroup G
   483| 
   484|   ψ0 : P0 →* D.what₂.LLˣ
   485| 
   486|   P1 : Subgroup G
   487| 
   488|   ψ1 : P1 →* D.what₂.LLˣ
   489| 
   490|   Dc : ∀ Zs : DefSub A.fam.amb, DefCols (A.side P1 ψ1 Zs)
   491| 
   492|   Sp : ∀ Zs : DefSub A.fam.amb, SPer (Dc Zs)
   493| 
   494|   Zsc : DefSub A.fam.amb → IndefScale A.fam.base

[structure] Formalism.IndefR.Links.RealDat  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:516-623, dom=1)
   516| structure RealDat (Ks : Type) [Field Ks] [NumberField Ks] [Algebra Ks D.what₂.LL] extends LevCh D T where
   517| 
   518|   hv0 : A.v0 = InfinitePlace.mk D.what₂.embLL
   519| 
   520|   eG : G ≃* G0 Pg D.R.r
   521| 
   522|   pl : Pl0 → Pl D.host.E
   523| 
   524|   Sb : Finset (Pl D.host.E)
   525| 
   526|   θ : InfFam D
   527| 
   528|   ψ : AddChar (AF D.host.F) ℂ
   529| 
   530|   MY : ∀ j, DSModel (Yc D j) (parB (Ptw D) (min j D.R.m))
   531| 
   532|   MX : DSModel D.sp.X' (parB (Ptw D) D.R.m)
   533| 
   534|   MW : ∀ i σ, DSModel (Wc D i) (parAt (Wc D i) σ)
   535| 
   536|   cX : CoefA D.sp.X'
   537| 
   538|   cV : ∀ i, CoefA (Vc D i)
   539| 
   540|   B : Bridge.FamReal D A cX.coef (fun i => (cV i).coef) (fun t => levEnvOf D.sp.X' βX (toLevCh.datXt t) pl (A.ok t))
   541|     (fun i t => levEnvOf (Vc D i) (βV i) (toLevCh.datVt i t) pl (A.ok t))
   542| 
   543|   prX : cX.W →ₗ[ℂ] SmT MX →ₗ[ℂ] ℂ
   544| 
   545|   HX : T → HMod (Bridge.Gf D.sp.X' → cX.W)
   546| 
   547|   HV : ∀ i, T → HMod (Bridge.Gf (Vc D i) → (cV i).W)
   548| 
   549|   HE : HMod (MMap (MY 0))
   550| 
   551|   HW : ∀ i σ, HMod (MMap (MW i σ))
   552| 
   553|   gE : Representation ℂ G HE.H
   554| 
   555|   gW : ∀ i σ, Representation ℂ G (HW i σ).H
   556| 
   557|   jX : ∀ t, A.fam.amb.FR t →ₛₗ[D.what₂.embLL] (HX t).H
   558| 
   559|   jV : ∀ i t, A.fam.amb.FL i t →ₛₗ[D.what₂.embLL] (HV i t).H
   560| 
   561|   νY : T → ∀ j, Measure (GA D (Yc D j))
   562|   fdY : T → ∀ j, Set (GA D (Yc D j))
   563| 
   564|   ν0 : Measure (GA D (Yc D 0))
   565|   fd0 : Set (GA D (Yc D 0))
   566| 
   567|   νX : T → Measure (GA D D.sp.X')
   568|   fdX : T → Set (GA D D.sp.X')
   569| 
   570|   νV : ∀ i, T → Measure (GA D (Vc D i))
   571|   fdV : ∀ i, T → Set (GA D (Vc D i))
   572| 
   573|   νW : ∀ i, Measure (GA D (Wc D i))
   574|   fdW : ∀ i, Set (GA D (Wc D i))
   575| 
   576|   ωY : T → ∀ k, GA D (Yc D k) × GA D (Yc D (k + 1)) →* Module.End ℂ (WO (Yc D k) (Yc D (k + 1)) → ℂ)
   577| 
   578|   ωX : T → GA D (Yc D (D.R.m - 1)) × GA D D.sp.X' →* Module.End ℂ (WO (Yc D (D.R.m - 1)) D.sp.X' → ℂ)
   579| 
   580|   ωP : ∀ i, T → GA D (Vc D i) × GA D (Wc D i) →* Module.End ℂ (WO (Vc D i) (Wc D i) → ℂ)
   581| 
   582|   vac : ∀ k, WO (Yc D k) (Yc D (k + 1)) → ℂ
   583|   vacX : WO (Yc D (D.R.m - 1)) D.sp.X' → ℂ
   584|   vacP : ∀ i, WO (Vc D i) (Wc D i) → ℂ
   585| 
   586|   vY : T → ∀ k, WO (Yc D k) (Yc D (k + 1)) → ℂ
   587|   vX : T → WO (Yc D (D.R.m - 1)) D.sp.X' → ℂ
   588| 
   589|   vP : ∀ i, T → WO (Vc D i) (Wc D i) → ℂ
   590| 
   591|   ItY : ∀ k, PolF D (Yc D (k + 1)).rank (Yc D k).rank →ₗ[ℂ] SmT (MY (k + 1)) →ₗ[ℂ] SmT (MY k)
   592|   ItX : PolF D D.sp.X'.rank (Yc D (D.R.m - 1)).rank →ₗ[ℂ] SmT MX →ₗ[ℂ] SmT (MY (D.R.m - 1))
   593| 
   594|   ioY : ∀ t k, MultT θ (MY (k + 1)) (levS _ (βY (k + 1)) (toLevCh.datYt t (k + 1) toLevCh.triv))
   595|       (levChi _ (βY (k + 1)) (toLevCh.datYt t (k + 1) toLevCh.triv)) →ₗ[ℂ]
   596|     MultT θ (MY k) (levS _ (βY k) (toLevCh.datYt t k toLevCh.triv)) (levChi _ (βY k) (toLevCh.datYt t k toLevCh.triv))
   597|   ioX : ∀ t, LinearMap.range (cX.toMap prX ∘ₗ (HX t).e) →ₗ[ℂ]
   598|     MultT θ (MY (D.R.m - 1)) (levS _ (βY (D.R.m - 1)) (toLevCh.datYt t (D.R.m - 1) toLevCh.triv))
   599|       (levChi _ (βY (D.R.m - 1)) (toLevCh.datYt t (D.R.m - 1) toLevCh.triv))
   600| 
   601|   Th : ∀ t, (HX t).H →ₗ[ℂ] HE.H
   602| 
   603|   BV : ∀ i, D.what₂.Tau → Matrix (Fin (Vc D i).rank) (Fin (Vc D i).rank) ℂ
   604| 
   605|   ioP : ∀ i, LowT (MW i (sg0 D A)) →ₗ[ℂ] (cV i).W →ₗ[ℂ] PolF D (Wc D i).rank (Vc D i).rank
   606| 
   607|   thF : ∀ i t, (HV i t).H →ₗ[ℂ] MMap (MW i (sg0 D A))
   608| 
   609|   thG : ∀ i t, (HV i t).H →ₗ[ℂ] (HW i (sg0 D A)).H
   610| 
   611|   nW : Fin D.R.m → ℕ
   612| 
   613|   FW : ∀ i, Arith.FormsL D.what₂.LL Ks (Fin (nW i) → D.what₂.LL) (fun σ => (HW i σ).H) G
   614| 
   615|   mu : HeightOneSpectrum (𝓞 D.what₂.LL) → T
   616|   twPl : Finset (HeightOneSpectrum (𝓞 D.what₂.LL))
   617| 
   618|   kap : ℝ
   619| 
   620|   lam : Fin D.R.m → T → A.fam.base.Ix → InfinitePlace D.what₂.LL → ℝ
   621| 
   622|   err0 : HeightOneSpectrum (𝓞 D.what₂.LL) → Fin D.R.m → ℝ

[structure] GlobalTheory.Hk3.Core  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/NormalFam.lean:89-96, dom=1)
    89| structure Core (R : RealDat D A Ks) (F : Face D A) : Prop where
    90|   lev : R.toLevCh.Is A.μ0
    91|   grp : R.IsGrp F
    92|   fam : R.IsFam
    93|   models : R.IsModels
    94|   chain : R.IsChain
    95|   thP : R.IsThP

[structure] GlobalTheory.LiftRows.Given  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/RealLowestKTypeCoeffSquareIntegrable.lean:28-36, dom=1)
    28| structure Given (F : Face D A) : Prop where
    29|   core : GlobalTheory.Hk3.Core R F
    30|   params : ∃ L : SizeData₂ D, Nonempty (ParameterChoice' D L)
    31|   irr : ∀ χ ∈ A.X, IsAbsIrrChar χ
    32|   types : GlobalTheory.IndefiniteRowSideFullHecke.CommutingLevelOperators.GoodTypes R
    33|   guard : FWT.QGuard R
    34|   gapR : ∀ (τ : D.what₂.Tau) (n : ℕ), n + 1 < D.R.r →
    35|     100 * (D.R.r : ℚ) ^ 4 ≤ Formalism.L2.NTheta.lamAt (D.hc τ) n - Formalism.L2.NTheta.lamAt (D.hc τ) (n + 1)

[def] Formalism.BasicNotions.NTypes.e0  (Formalism/SharpRestriction/LevelLetterCocycles/DataN.lean:1001-1008, dom=1)
  1001| def e0 : MonoidAlgebra ℂ (G0g N) :=
  1002|   haveI : ∀ k, NeZero (H.g k) := fun k => ⟨(H.g_prime k).ne_zero⟩
  1003|   haveI : ∀ k, Fact (H.g k).Prime := fun k => ⟨H.g_prime k⟩
  1004|   MonoidAlgebra.ofCoeff <| Finsupp.equivFunOnFinite.symm fun g : G0g N =>
  1005|     ∑ᶠ a : (∀ kv : (Σ k : Fin 2, N.PlG k), (Fin R.r → ZMod (H.g kv.1))),
  1006|       (open Classical in if X.goodTuple (fun k v => Formalism.CyclotomicNorms.monicOf (a ⟨k, v⟩)) then
  1007|         ∏ kv : (Σ k : Fin 2, N.PlG k), (X.eSer kv.1 (Formalism.CyclotomicNorms.monicOf (a kv))).coeff (g kv) else 0)

[def] Formalism.IndefR.WeilFull.RealAtO  (Formalism/LocalToGlobal/IndefiniteReal/WeilFull.lean:39-53, dom=1)
    39| def RealAtO (ψ : AddChar (AF D.host.F) ℂ) (S T : HSp D) (χS χT : (AE D)ˣ →* Circle)
    40|     (om : GA D S × GA D T →* Module.End ℂ (WO S T → ℂ)) : Prop :=
    41|   LineAtExists D →
    42|   ∀ (θ : InfFam D) sS sT BS BT (pS pT : D.what₂.Tau → ℕ), PairSetup ψ θ S T sS sT BS BT pS pT →
    43|     ∀ (τ : D.what₂.Tau) (αS αT : ℚ), HasInfExp D χS τ αS → HasInfExp D χT τ αT →
    44|     ∀ (XS : Matrix (Fin S.rank) (Fin S.rank) ℂ) (XT : Matrix (Fin T.rank) (Fin T.rank) ℂ),
    45|       XS ∈ lieAt S τ → XT ∈ lieAt T τ →
    46|         ∀ f : WO S T → ℂ, IsThetaFunO ψ S T f → IsFockVacAt (heisO ψ S T) θ τ (cplxO (sS τ) (sT τ)) f →
    47|           ∀ (P : MvPolynomial (FVar D T.rank S.rank) ℂ) (x : WO S T),
    48|             HasDerivAt (fun t : ℝ => om (oneP θ S τ XS t, oneP θ T τ XT t) (pureTensorO ψ θ S T sS sT BS BT f P) x)
    49|               (pureTensorO ψ θ S T sS sT BS BT f
    50|                 (quadOp τ (sS τ) (BS τ) XS (sT τ) (BT τ) XT (pS τ) (pT τ) P +
    51|                   (halfTrJ (sS τ) (BS τ) XS (sT τ) (BT τ) XT (pS τ) (pT τ) + (αS : ℂ) * XT.trace -
    52|                     (αT : ℂ) * XS.trace) • P) x) 0

[structure] GlobalTheory.RowClaim.HidaSetting  (Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/FormulaAt.lean:22-62, dom=1)
    22| structure HidaSetting (large₂ : SizeData₂ D) (R : RealDat D A Ks) (F : Face D A) : Prop where
    23| 
    24|   size : GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.SizeRows large₂
    25| 
    26|   eser : GlobalTheory.GLq.ESerTie D
    27| 
    28|   host : HostHyp D
    29| 
    30|   hF : D.host.F = maximalRealSubfield D.host.E
    31| 
    32|   core : GlobalTheory.Hk3.Core R F
    33| 
    34|   mu_off : R.tup_mu_off
    35| 
    36|   mu_used : R.tup_mu_used
    37| 
    38|   mu_ne : R.tup_mu_ne
    39| 
    40|   mu_conj : R.tup_mu_conj
    41| 
    42|   mu_on : R.tup_mu_on
    43| 
    44|   grp : R.grp_record
    45| 
    46|   guard : Formalism.IndefR.FWT.QGuard R
    47| 
    48|   fin : Finite T
    49| 
    50|   fullY : ∀ t k, k + 1 < D.R.m → IsWeilFull R.ψ (Yc D k) (Yc D (k + 1)) (Lift.chrStep (R.toLevCh.mu t) R.eta (k + 1)).1
    51|     (Lift.chrStep (R.toLevCh.mu t) R.eta (k + 1)).2 (R.ωY t k)
    52| 
    53|   fullX : ∀ t, IsWeilFull R.ψ (Yc D (D.R.m - 1)) D.sp.X' (Lift.chrStep (R.toLevCh.mu t) R.eta D.R.m).1
    54|     (Lift.chrStep (R.toLevCh.mu t) R.eta D.R.m).2 (R.ωX t)
    55| 
    56|   std : IsStdChar D R.ψ (-1)
    57| 
    58|   stdX : (∀ a b, D.sp.X'.hT (D.sp.X'.frame a) (D.sp.X'.frame b) = if a = b then 1 else 0) ∧
    59|     D.sp.X'.L0 = Submodule.span (𝓞 D.host.E) (Set.range D.sp.X'.frame)
    60| 
    61|   betaX : R.βX = 1
```

## ROW DISPOSITIONS

| Row line | Request | Disposition | Labels / Notes |
|---|---|---|---|
| 49 | realisation-data unit should close `P6.S6.R08.ledger` items | `ALREADY_SATISFIED` | All items formerly open in `rem:P6.S6.R08.ledger` were closed in Pass 3 (and converted to a non-Ledger `[Note]` remark in `P6_S6_a.tex`): `res:P6.S4.R05.D1`--`D3` (`P6_S4_b.tex`: `FamIn`, `Face`, `LevCh`, `RealDat`, `LiftRows.Given`, `Hk3.Core`, `IsWeilFull`/`RealAtO`), `res:P0.S2.R04d` (`ParameterChoice'`), `res:P14.S2.R30ba.D1`~(a) (`FamIn`), `res:P11.S5.R07.D1`~(b) (`NTypes.e0`), and `res:P6.S6.R08.D1`--`D6`, `res:P6.S6.R08.L1`, `res:P6.S6.R10b.D2` (`GridData`, `RealDat`, `Hk3.Core`, `RealAtO`, `oddE0`, `unfTerm`, `IsSquareConst`, `form_Th`, `GridPre`). Local `\cref` pointers updated in `P6_S5_a.tex` lines 454 and 487 (`rem:P6S5a.ledgerR05`). |

## CHANGED OR ADDED RESULTS

none

## LEDGER IMPACT

`P6_S5_a.tex` had 0 open Ledger remarks before Stage C and still has 0 after (`ledger_delta = 0`). The existing non-Ledger remark `rem:P6S5a.ledgerR05` (and the prose *Realisation data* paragraph on line 454) were updated to remove the stale sub-item pointer `\cref{res:P6.S4.R05.ledger}~(iii)` and cite `res:P6.S4.R05.D1,res:P6.S4.R05.D2,res:P6.S4.R05.D3`, `res:P0.S2.R04d`, `res:P6.S6.R08.D2,res:P6.S6.R08.D3`, `res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b), `rem:P6.S4.R03.ledger`~(ii), `res:P6.S4.R05.ledger`, and `rem:P6.S6.R08.ledger`.
