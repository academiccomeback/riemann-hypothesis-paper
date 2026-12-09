## SUMMARY

Stage C audit of the six `NEEDS_WRITER.md` rows assigned to `P6_S4_a` (lines 43--48, `[ED6_a]`, originated by `P6_S4_b`, `P6_S5_a`, and `P6_S6_a` in Passes 1--2 on 2 Dec 2026, before Stage A Pass 3 ran on 5--6 Dec 2026).

**Result:** All six rows are **`ALREADY_SATISFIED`** (verified field-by-field against verbatim `rhq.py src`/`file` output and against the Pass 3 definitions and Referee 3 audits of `P6_S4_b.tex`, `P6_S6_a.tex`, and `P0_S2_b.tex`). Specifically:
- `P6_S4_b.tex` (immediately following `P6_S4_a.tex` in Part VI, Section 4; independently audited and repaired in `P6_S4_b.referee3.md`) defines in full:
  - `res:P6.S4.R05.D1`: family data (`FamIn`, `CSD`), faces (`Face`), auxiliary building blocks (`CoefA`, `HMod`, `FormsL`), level-and-twist data (`LevCh`, 17 fields) and level envelopes, bridge realisations (`Bridge.FamReal`), and real data (`RealDat`, all 56 additional fields);
  - `res:P6.S4.R05.D2`: standing conditions `(G1)`--`(G7)` (`GlobalTheory.LiftRows.Given` and `GlobalTheory.Hk3.Core`), unfolding all 19 level-and-twist laws (`LevCh.Is`), all 5 group laws (`IsGrp`), all 8 family laws (`IsFam` with all 12 clauses of `Bridge.FamTie`), all 21 model laws (`IsModels`), all 11 chain laws (`IsChain`), all 7 theta-pair laws (`IsThP`, including `IsThPVecOf`, `IsIoW`, `Delta`, `IsThetaP`, `thG`), parameter choices (`ParameterChoice'`, citing `res:P0.S2.R04d`, which unfolds all 23 constants and 65 conditions (P1)--(P65)), absolute irreducibility (`IsAbsIrrChar`), good types (`GoodTypes`), guard (`FWT.QGuard`/`QHalf`), and the archimedean gap (`lamAt`);
  - `res:P6.S4.R05.D3`: full Weil representations `(W1)`--`(W3)` (`IsWeilFull`, `RealDat.FullP`, `SphInertAtO`, `RealAtO`).
- `P6_S6_a.tex` (independently audited and repaired in `P6_S6_a.referee3.md`) already closed and converted `rem:P6.S6.R08.ledger` to a non-Ledger `[Note]` remark via `res:P14.S2.R30ba.D1`~(a) (`FamIn`), `res:P11.S5.R07.D1`~(b) (`NTypes.e0`), `res:P6.S6.R08.D2` (`RealDat`, `LevCh`, `Face`, `Bridge.FamTie`, `SumChoice`, `LevCh.Is`, and all six core law groups of `GlobalTheory.Hk3.Core`), and `res:P6.S6.R08.D3` (`WeilFull.RealAtO`), with `FWT.QGuard` also stated in `res:P6.S6.R08`~(a)(H12).

**Local pointer cleanup in `P6_S4_a.tex`:**
1. Fixed a Pass 3 sub-item typo on line 398 (*Real data* paragraph), where `\cref{res:P6.S6.R08.D2}~(b), (d), (g), (h), (j)` pointed to `(b)` (Faces) rather than `(a), (c)` (level-character data and real data), updating it to `\cref{res:P6.S6.R08.D2}~(a)--(j)` and `\cref{res:P6.S6.R08.D3}` and adding direct pointers to `\cref{res:P6.S4.R05.D1}`, `\cref{res:P6.S4.R05.D2}`, `\cref{res:P6.S4.R05.D3}`, and `\cref{res:P0.S2.R04d}`.
2. Updated the non-Ledger `[Note]` remark `rem:P6.S4.R03.ledger`~(ii) (line 689) to cite `\cref{res:P6.S4.R05.D1,res:P6.S4.R05.D2,res:P6.S4.R05.D3}`, `\cref{res:P0.S2.R04d}`, `\cref{res:P14.S2.R30ba.D1}~(a)`, `\cref{res:P11.S5.R07.D1}~(b)`, and `\cref{res:P6.S6.R08.D2,res:P6.S6.R08.D3}`.

**Compile verification** (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S4_a.tex" --name P6_S4_a_stC`): OK, 61 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character:` lines in `main.log`, `0` non-ASCII bytes, pure CRLF (857/857), `108/108` unique `\cref` targets resolved locally or in `label_index.tsv`, `0` overfull boxes in edited lines.

### Verbatim `rhq.py` evidence

```lean
[structure] Formalism.IndefR.Links.LevCh  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:388-420, dom=1)
   388| structure LevCh (T : Type) where
   390|   C : Formalism.L2.Host.CharFrame D
   392|   xiH : T → Formalism.L2.Host.HChar D.host.E
   394|   mu0 : ℕ → ((AE D)ˣ →* Circle)
   396|   eta : (AE D)ˣ →* Circle
   398|   xi : T → ((AE D)ˣ →* Circle)
   400|   Pg : Finset (Pl D.host.E)
   402|   Q : T → Finset (Pl D.host.E)
   404|   chi : ℕ → ∀ PP : Pl D.host.E, (kP PP)ˣ →* ℂˣ
   406|   xiR : T → ∀ PP : Pl D.host.E, (kP PP)ˣ →* ℂˣ
   408|   ΛY : ∀ j, Submodule (𝓞 D.host.E) (Fin (Yc D j).rank → D.host.E)
   409|   ΛX : Submodule (𝓞 D.host.E) (Fin D.sp.X'.rank → D.host.E)
   410|   ΛV : ∀ i, Submodule (𝓞 D.host.E) (Fin (Vc D i).rank → D.host.E)
   411|   ΛW : ∀ i, Submodule (𝓞 D.host.E) (Fin (Wc D i).rank → D.host.E)
   413|   βY : ∀ j, GL (Fin (Yc D j).rank) (EAf D)
   415|   βX : GL (Fin D.sp.X'.rank) (EAf D)
   417|   βV : ∀ i, GL (Fin (Vc D i).rank) (EAf D)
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

[structure] Formalism.IndefR.Links.RealDat  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:516-623, dom=1)
   516| structure RealDat (Ks : Type) [Field Ks] [NumberField Ks] [Algebra Ks D.what₂.LL] extends LevCh D T where
   518|   hv0 : A.v0 = InfinitePlace.mk D.what₂.embLL
   520|   eG : G ≃* G0 Pg D.R.r
   522|   pl : Pl0 → Pl D.host.E
   524|   Sb : Finset (Pl D.host.E)
   526|   θ : InfFam D
   528|   ψ : AddChar (AF D.host.F) ℂ
   530|   MY : ∀ j, DSModel (Yc D j) (parB (Ptw D) (min j D.R.m))
   532|   MX : DSModel D.sp.X' (parB (Ptw D) D.R.m)
   534|   MW : ∀ i σ, DSModel (Wc D i) (parAt (Wc D i) σ)
   536|   cX : CoefA D.sp.X'
   538|   cV : ∀ i, CoefA (Vc D i)
   540|   B : Bridge.FamReal D A cX.coef (fun i => (cV i).coef) (fun t => levEnvOf D.sp.X' βX (toLevCh.datXt t) pl (A.ok t))
   541|     (fun i t => levEnvOf (Vc D i) (βV i) (toLevCh.datVt i t) pl (A.ok t))
   543|   prX : cX.W →ₗ[ℂ] SmT MX →ₗ[ℂ] ℂ
   545|   HX : T → HMod (Bridge.Gf D.sp.X' → cX.W)
   547|   HV : ∀ i, T → HMod (Bridge.Gf (Vc D i) → (cV i).W)
   549|   HE : HMod (MMap (MY 0))
   551|   HW : ∀ i σ, HMod (MMap (MW i σ))
   553|   gE : Representation ℂ G HE.H
   555|   gW : ∀ i σ, Representation ℂ G (HW i σ).H
   557|   jX : ∀ t, A.fam.amb.FR t →ₛₗ[D.what₂.embLL] (HX t).H
   559|   jV : ∀ i t, A.fam.amb.FL i t →ₛₗ[D.what₂.embLL] (HV i t).H
   561|   νY : T → ∀ j, Measure (GA D (Yc D j))
   562|   fdY : T → ∀ j, Set (GA D (Yc D j))
   564|   ν0 : Measure (GA D (Yc D 0))
   565|   fd0 : Set (GA D (Yc D 0))
   567|   νX : T → Measure (GA D D.sp.X')
   568|   fdX : T → Set (GA D D.sp.X')
   570|   νV : ∀ i, T → Measure (GA D (Vc D i))
   571|   fdV : ∀ i, T → Set (GA D (Vc D i))
   573|   νW : ∀ i, Measure (GA D (Wc D i))
   574|   fdW : ∀ i, Set (GA D (Wc D i))
   576|   ωY : T → ∀ k, GA D (Yc D k) × GA D (Yc D (k + 1)) →* Module.End ℂ (WO (Yc D k) (Yc D (k + 1)) → ℂ)
   578|   ωX : T → GA D (Yc D (D.R.m - 1)) × GA D D.sp.X' →* Module.End ℂ (WO (Yc D (D.R.m - 1)) D.sp.X' → ℂ)
   580|   ωP : ∀ i, T → GA D (Vc D i) × GA D (Wc D i) →* Module.End ℂ (WO (Vc D i) (Wc D i) → ℂ)
   582|   vac : ∀ k, WO (Yc D k) (Yc D (k + 1)) → ℂ
   583|   vacX : WO (Yc D (D.R.m - 1)) D.sp.X' → ℂ
   584|   vacP : ∀ i, WO (Vc D i) (Wc D i) → ℂ
   586|   vY : T → ∀ k, WO (Yc D k) (Yc D (k + 1)) → ℂ
   587|   vX : T → WO (Yc D (D.R.m - 1)) D.sp.X' → ℂ
   589|   vP : ∀ i, T → WO (Vc D i) (Wc D i) → ℂ
   591|   ItY : ∀ k, PolF D (Yc D (k + 1)).rank (Yc D k).rank →ₗ[ℂ] SmT (MY (k + 1)) →ₗ[ℂ] SmT (MY k)
   592|   ItX : PolF D D.sp.X'.rank (Yc D (D.R.m - 1)).rank →ₗ[ℂ] SmT MX →ₗ[ℂ] SmT (MY (D.R.m - 1))
   594|   ioY : ∀ t k, MultT θ (MY (k + 1)) (levS _ (βY (k + 1)) (toLevCh.datYt t (k + 1) toLevCh.triv))
   595|       (levChi _ (βY (k + 1)) (toLevCh.datYt t (k + 1) toLevCh.triv)) →ₗ[ℂ]
   596|     MultT θ (MY k) (levS _ (βY k) (toLevCh.datYt t k toLevCh.triv)) (levChi _ (βY k) (toLevCh.datYt t k toLevCh.triv))
   597|   ioX : ∀ t, LinearMap.range (cX.toMap prX ∘ₗ (HX t).e) →ₗ[ℂ]
   598|     MultT θ (MY (D.R.m - 1)) (levS _ (βY (D.R.m - 1)) (toLevCh.datYt t (D.R.m - 1) toLevCh.triv))
   599|       (levChi _ (βY (D.R.m - 1)) (toLevCh.datYt t (D.R.m - 1) toLevCh.triv))
   601|   Th : ∀ t, (HX t).H →ₗ[ℂ] HE.H
   603|   BV : ∀ i, D.what₂.Tau → Matrix (Fin (Vc D i).rank) (Fin (Vc D i).rank) ℂ
   605|   ioP : ∀ i, LowT (MW i (sg0 D A)) →ₗ[ℂ] (cV i).W →ₗ[ℂ] PolF D (Wc D i).rank (Vc D i).rank
   607|   thF : ∀ i t, (HV i t).H →ₗ[ℂ] MMap (MW i (sg0 D A))
   609|   thG : ∀ i t, (HV i t).H →ₗ[ℂ] (HW i (sg0 D A)).H
   611|   nW : Fin D.R.m → ℕ
   613|   FW : ∀ i, Arith.FormsL D.what₂.LL Ks (Fin (nW i) → D.what₂.LL) (fun σ => (HW i σ).H) G
   615|   mu : HeightOneSpectrum (𝓞 D.what₂.LL) → T
   616|   twPl : Finset (HeightOneSpectrum (𝓞 D.what₂.LL))
   618|   kap : ℝ
   620|   lam : Fin D.R.m → T → A.fam.base.Ix → InfinitePlace D.what₂.LL → ℝ
   622|   err0 : HeightOneSpectrum (𝓞 D.what₂.LL) → Fin D.R.m → ℝ

[structure] Formalism.IndefR.Links.RealDat.IsGrp  (Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:122-128, dom=1)
   122| structure IsGrp : Prop where
   123|   red_R : R.grp_red_R
   124|   red_L : R.grp_red_L
   125|   levels : R.grp_levels F
   126|   record : R.grp_record
   127|   chiW : R.grp_chiW

[structure] Formalism.IndefR.Links.RealDat.IsFam  (Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:155-164, dom=1)
   155| structure IsFam : Prop where
   156|   tie : R.fam_tie
   157|   Sb : R.fam_Sb
   158|   roots : R.fam_roots
   159|   pl_onto : R.fam_pl_onto
   160|   degR : fam_degR (A := A)
   161|   degL : fam_degL (A := A)
   162|   muVal : R.fam_muVal
   163|   etaVal : R.fam_etaVal

[structure] Formalism.IndefR.Links.RealDat.IsModels  (Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:232-254, dom=2)
   232| structure IsModels : Prop where
   233|   inf : R.models_inf
   234|   vpos : models_vpos (D := D)
   235|   cX : R.models_cX
   236|   cV : R.models_cV
   237|   prX : R.models_prX
   238|   HX : R.models_HX
   239|   HV : R.models_HV
   240|   HE : R.models_HE
   241|   HW : R.models_HW
   242|   gE : R.models_gE
   243|   gW : R.models_gW
   244|   jX : R.models_jX
   245|   jV : R.models_jV
   246|   νY : R.models_νY
   247|   νY' : R.models_νY'
   248|   ν0 : R.models_ν0
   249|   νX : R.models_νX
   250|   νV : R.models_νV
   251|   νW : R.models_νW
   252|   BV : R.models_BV
   253|   order : R.models_order

[structure] Formalism.IndefR.Links.RealDat.IsChain  (Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:292-304, outside-cone)
   292| structure IsChain : Prop where
   293|   ωY : R.chain_ωY
   294|   ωX : R.chain_ωX
   295|   vY : R.chain_vY
   296|   vX : R.chain_vX
   297|   ptY : R.chain_ptY
   298|   ptX : R.chain_ptX
   299|   ItY : R.chain_ItY
   300|   ItX : R.chain_ItX
   301|   ioY : R.chain_ioY
   302|   ioX : R.chain_ioX
   303|   Th : R.chain_Th

[structure] Formalism.IndefR.Links.RealDat.IsThP  (Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:331-339, outside-cone)
   331| structure IsThP : Prop where
   332|   ωP : R.thP_ωP
   333|   vP : R.thP_vP
   334|   pt_theta : R.thP_pt_theta
   335|   ioP : R.thP_ioP
   336|   thF_mem : R.thP_thF_mem
   337|   thF : R.thP_thF
   338|   thG : R.thP_thG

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

[def] GlobalTheory.IndefiniteRowSideFullHecke.CommutingLevelOperators.GoodTypes  (Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/CommutingLevelOperators.lean:137-149, dom=1)
   137| def GoodTypes : Prop :=
   138|   ∀ k : Fin 2, haveI : Fact (D.host.g k).Prime := ⟨D.host.g_prime k⟩
   139|     ∃ L : GlobalTheory.GLq.LabelDatum (D.host.g k), L.teich = D.ntypes.teichC k ∧
   140|       (∀ f, D.ntypes.eSer k f = GlobalTheory.GLq.eSerC L D.R.r f) ∧
   141|       ∀ (v : D.nd.PlG k) (j : Fin D.R.m) (PP : Pl D.host.E), R.C.P.Div k PP →
   142|         ∀ (a : ℕ) (u : (kP PP)ˣ), (a : Formalism.CyclotomicNorms.Fbar (D.host.g k)) = L.gen 1 → (u : kP PP) = (a : kP PP) →
   143|           L.teich (algebraMap (ZMod (D.host.g k)) (Formalism.CyclotomicNorms.Fbar (D.host.g k))
   144|               ((D.nd.chiT k v j : (ZMod (D.host.g k))ˣ) : ZMod (D.host.g k))) =
   145|             ((R.chi ((j : ℕ) + 1) PP u : ℂˣ) : ℂ) ∨
   146|           L.teich (algebraMap (ZMod (D.host.g k)) (Formalism.CyclotomicNorms.Fbar (D.host.g k))
   147|               ((D.nd.chiT k v j : (ZMod (D.host.g k))ˣ) : ZMod (D.host.g k))) =
   148|             (((R.chi ((j : ℕ) + 1) PP u)⁻¹ : ℂˣ) : ℂ)

[def] Formalism.IndefR.FWT.QHalf  (Formalism/LocalToGlobal/IndefiniteReal/OneMapT.lean:128-131, dom=1)
   128| def QHalf {Ks : Type} [Field Ks] [NumberField Ks] [Algebra Ks D.what₂.LL] (R : RealDat D A Ks) : Prop :=
   129|   ∀ t, ∀ PP ∈ R.Q t, ∀ PP' ∈ R.Q t, (∃ p : ℕ, p.Prime ∧ (p : 𝓞 D.host.E) ∈ PP.asIdeal ∧ (p : 𝓞 D.host.E) ∈ PP'.asIdeal) →
   130|     PP.asIdeal.comap (algebraMap (𝓞 D.host.K) (𝓞 D.host.E)) = PP'.asIdeal.comap (algebraMap (𝓞 D.host.K) (𝓞 D.host.E))

[def] Formalism.IndefR.FWT.QGuard  (Formalism/LocalToGlobal/IndefiniteReal/OneMapT.lean:132-134, dom=2)
   132| def QGuard {Ks : Type} [Field Ks] [NumberField Ks] [Algebra Ks D.what₂.LL] (R : RealDat D A Ks) : Prop :=
   133|   QHalf R ∧ ∀ t, ∀ PP ∈ R.Q t, ((D.host.QS * D.host.q * Ideal.absNorm D.host.ccK : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal

[structure] Formalism.BasicNotions.ParameterChoice'  (Formalism/LocalRingCardinality/DataParams.lean:62-292, dom=1)
    62| structure ParameterChoice' (D : D7) (L : SizeData₂ D) : Type where
    -- 23 positive real constants (lines 64-129) and 65 conditions (lines 131-291), unfolded verbatim in res:P0.S2.R04d
```

## ROW DISPOSITIONS

| Row line | Request | Disposition | Labels / Notes |
|---|---|---|---|
| 43 | a defining unit for real data with all clauses (`RealDat.IsModels` 21 clauses, `IsChain`, `IsThP`, `IsFam`, `LiftRows.Given`, `GoodTypes`, `FWT.QGuard`, `ParameterChoice'`) | `ALREADY_SATISFIED` | Unfolded field-by-field in Pass 3 and audited in `P6_S4_b.referee3.md` and `P6_S6_a.referee3.md`: `res:P6.S4.R05.D1` (`RealDat`, `LevCh`, `FamIn`, `Face`, `Bridge.FamReal`), `res:P6.S4.R05.D2` (`LiftRows.Given`, `Hk3.Core`, `LevCh.Is` 19 clauses, `IsGrp` 5, `IsFam` 8, `IsModels` 21, `IsChain` 11, `IsThP` 7, `IsAbsIrrChar`, `GoodTypes`, `FWT.QGuard`/`QHalf`, `lamAt` gap), `res:P6.S6.R08.D2` (`RealDat`, `Hk3.Core`), `res:P6.S6.R08`~(a)(H12) (`QGuard`), and `res:P0.S2.R04d` (`ParameterChoice'`, 23 constants and 65 conditions (P1)--(P65), cited in `res:P6.S4.R05.D2`~(G3)). Local `\cref` pointers added/fixed in `P6_S4_a.tex` lines 398 and 689. |
| 44 | a defining unit for real data and `(G)` (`Formalism.IndefR.Links.RealDat`, `GlobalTheory.LiftRows.Given`, `GlobalTheory.Hk3.Core`) | `ALREADY_SATISFIED` | Defined in full in `res:P6.S4.R05.D1` (`RealDat`), `res:P6.S4.R05.D2` (`LiftRows.Given`, `Hk3.Core`), and `res:P6.S6.R08.D2` (`Hk3.Core`, `RealDat`). Local `\cref` pointers added in `P6_S4_a.tex` lines 398 and 689. |
| 45 | the same unit should close `P6.S6.R08.ledger` (1), (2) | `ALREADY_SATISFIED` | `rem:P6.S6.R08.ledger` in `P6_S6_a.tex` was closed in Pass 3 (6 Dec 2026) and converted to a non-Ledger `[Note]` remark: item~(1) by `res:P14.S2.R30ba.D1`~(a) (`FamIn`) and `res:P6.S6.R08.D2`~(a)--(d) (plus `res:P6.S4.R05.D1`); item~(2) by `res:P6.S6.R08.D2`~(e)--(j) (`LevCh.Is`, `Hk3.Core`), `res:P11.S5.R07.D1`~(b) (`NTypes.e0`), and `res:P6.S6.R08.D3` (`WeilFull.RealAtO`; plus `res:P6.S4.R05.D2`--`D3`). Cross-referenced in `rem:P6.S4.R03.ledger`~(ii). |
| 46 | a defining unit for real data with all laws | `ALREADY_SATISFIED` | Unfolded in full in `res:P6.S4.R05.D1`--`D3` (`P6_S4_b.tex`) and `res:P6.S6.R08.D2`--`D3` (`P6_S6_a.tex`). Local `\cref` pointers added/fixed in `P6_S4_a.tex` lines 398 and 689. |
| 47 | complete the clause lists of the laws and of `(G1)` | `ALREADY_SATISFIED` | All 19 clauses of `(G1)` (`LevCh.Is`) and all 52 core-law clauses (`IsGrp` 5, `IsFam` 8 + `FamTie` 12, `IsModels` 21, `IsChain` 11, `IsThP` 7) are unfolded in full in `res:P6.S4.R05.D2`~(G1), (G2a)--(G2e) (`P6_S4_b.tex`) and `res:P6.S6.R08.D2`~(d)--(j) (`P6_S6_a.tex`). Cross-referenced in `P6_S4_a.tex` lines 398 and 689. |
| 48 | define the realisation data in full in one unit | `ALREADY_SATISFIED` | Defined in full in `res:P6.S4.R05.D1`--`D3` (`P6_S4_b.tex`) and `res:P6.S6.R08.D2`--`D3` (`P6_S6_a.tex`, with `res:P14.S2.R30ba.D1`~(a) and `res:P11.S5.R07.D1`~(b)). Cross-referenced in `P6_S4_a.tex` lines 398 and 689. |

## CHANGED OR ADDED RESULTS

none

## LEDGER IMPACT

`P6_S4_a.tex` had 0 open Ledger remarks before Stage C and still has 0 after (`ledger_delta = 0`). The existing non-Ledger `[Note]` remark `rem:P6.S4.R03.ledger`~(ii) (and the prose *Real data* paragraph on line 398) were updated with complete cross-references to `res:P6.S4.R05.D1`--`D3`, `res:P0.S2.R04d`, `res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b), and `res:P6.S6.R08.D2`--`D3` (fixing the Pass 3 sub-item typo `res:P6.S6.R08.D2`~(b) $\to$ `(a)--(j)` on line 398).
