# Stage C Independent Referee Report — `P6_S5_a`

Blind Lean unfolding notes written BEFORE reading `P6_S5_a.tex`, `P6_S5_a.stageC.md`, or `STAGE C` in `P6_S5_a.evidence.md`:
`E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageC_P6_S5_a/blind_lean_notes.md`.

## STATEMENT AUDIT

- Audited item (1): `rem:P6S5a.ledgerR05` (changed non-Ledger remark `[Formal sources of the realisation data]`, lines 486--489; companion Stage C prose edit in *Realisation data*, line 454).
- Integrity check vs `before_stageC/P6_S5_a.tex`: `0` deleted labels, `0` added labels, `22/22` `\Origin` lines preserved, `26/26` `\Lean` lines preserved, `0` open `[Ledger]` remarks before and after Stage C.
- Verdict (writer's text BEFORE referee repair): **`DEVIATION`** (minor; `0` blockers, `0` majors, `0` wrong).
  - **What is exact:**
    - Every one of the 33 Lean declarations on the `\Lean` line (line 489) exists in `lean-archive/lean/src` and matches its described mathematical role in `rem:P6S5a.ledgerR05` and the surrounding proofs of `res:P6.S5.R05.L1`--`res:P6.S5.R07`.
    - The disposition `ALREADY_SATISFIED` for `NEEDS_WRITER.md` row 49 is independently confirmed: every component of `RealDat`, `LevCh`, `Face`, `FamIn`, `CoefA`, `HMod`, `FormsL`, `Bridge.FamReal` and every standing clause of `LiftRows.Given` / `Hk3.Core` (`LevCh.Is` 19 clauses, `IsGrp` 5, `IsFam` 8 + `Bridge.FamTie`, `IsModels` 21, `IsChain` 11, `IsThP` 7, `ParameterChoice'`, `IsAbsIrrChar`, `GoodTypes`, `FWT.QGuard`/`QHalf`, `lamAt` gap) plus full Weil representations (`IsWeilFull`, `RealAtO`) and `NTypes.e0` are unfolded field-by-field in the cited definitions (`res:P6.S4.R05.D1`--`D3`, `res:P0.S2.R04d`, `res:P6.S6.R08.D2`--`D3`, `res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b)), and `rem:P6.S6.R08.ledger`, `res:P6.S4.R05.ledger`, and `rem:P6.S4.R03.ledger` are all closed non-Ledger `[Note]` remarks.
    - All newly inserted sub-item citations in lines 454 and 487 were checked directly in the target `.tex` files and match verbatim:
      - `res:P6.S4.R05.D2}~(G2c)(3), (5)` -> `P6_S4_b.tex:170--171` (`c_{X'}` valid coefficient datum and `pr_{X'}` `U(X')_\infty`-invariant);
      - `res:P6.S6.R08.D2}~(a)--(c), (e)--(j), (h)(M3), (M5)` -> `P6_S6_a.tex:360--466` (`FamIn`/`LevCh`, `Face`, `RealDat`, six core law groups, `(M3)` `c_X` admissible, `(M5)` `pr_X` invariant);
      - `res:P14.S2.R30ba.D1}~(a)` -> `P14_S2_i.tex:362--379` (`FamIn`);
      - `res:P11.S5.R07.D1}~(b)` -> `P11_S5_c.tex:15` (type record and good idempotent `e_0`);
      - `rem:P6.S4.R03.ledger}~(ii)` -> `P6_S4_a.tex:689` (item `(ii)` explicitly present);
      - `res:P6.S4.R05.ledger` -> `P6_S4_b.tex:1053--1055` (stale `~(iii)` properly removed);
      - `rem:P6.S6.R08.ledger` -> `P6_S6_a.tex:612--614` (`[Note]` remark).
  - **Minor defect found and repaired in place:**
    - In `rem:P6S5a.ledgerR05` (line 487) and the companion prose paragraph *Realisation data* (line 454), Stage C left intact the pre-Pass-3 positional pointer `the paragraph before \cref{res:P6.S4.R05.L1}`. Since Pass 3 inserted `res:P6.S4.R05.D1`--`D3` (`P6_S4_b.tex:109--234`) and `\emph{The criterion} (DN)` (`P6_S4_b.tex:236--239`) before `res:P6.S4.R05.L1` (`P6_S4_b.tex:241`), the paragraph immediately before `res:P6.S4.R05.L1` is now `(DN)`, whereas `\mu\in\mathrm{Tup}` is introduced at `P6_S4_b.tex:4--18` and eigensystems are defined in `\emph{Hecke operators and eigensystems}` at `P6_S4_b.tex:51--75` (both before `res:P6.S4.R05.D1`).
    - **Repair applied:**
      - Line 454: `of \cref{res:P6.S4.R05.D1} and the paragraph before \cref{res:P6.S4.R05.L1}` -> `of \cref{res:P6.S4.R05.D1} and the opening paragraph before it`.
      - Line 487: `in the paragraph before \cref{res:P6.S4.R05.L1}` -> `in the paragraph \emph{Hecke operators and eigensystems} before \cref{res:P6.S4.R05.D1}`.

### Verbatim `rhq.py` Evidence

```lean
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

[def] Formalism.IndefR.Links.HMod.Is  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:172-174, outside-cone)
   172| def HMod.Is {X : Type} [AddCommGroup X] [Module ℂ X] (M : HMod X) (V : Submodule ℂ X) (ip : X → X → ℂ) : Prop :=
   173|   Function.Injective M.e ∧ LinearMap.range M.e = V ∧ ∀ x y, inner ℂ x y = ip (M.e x) (M.e y)

[def] Formalism.IndefR.Links.RealDat.e0  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:630-632, dom=1)
   630| def e0 : (GA D (Yc D 0) → ℂ) →ₗ[ℂ] (GA D (Yc D 0) → ℂ) :=
   631|   gaL (Yc D 0) (R.βY 0) (R.dat0 R.triv) R.eG (eC (A := A) D.what₂.embLL)

[def] Formalism.IndefR.Links.RealDat.thDn  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:652-655, dom=1)
   652| def thDn (t : T) : (R.HX t).H →ₗ[ℂ] (SmT (R.MY 0) →ₗ[ℂ] (GA D (Yc D 0) → ℂ)) :=
   653|   (R.CC t 0).subtype ∘ₗ Lift.thetaDn (R.CC t) (R.ioY t) (D.R.m - 1) ∘ₗ R.ioX t ∘ₗ
   654|     (R.cX.toMap R.prX ∘ₗ (R.HX t).e).rangeRestrict

[def] GlobalTheory.IndefiniteRowSideFullHecke.LabelSettingScalars.rowPart  (Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/LabelSettingScalars.lean:27-29, dom=1)
    27| def rowPart (Sb : Finset (HeightOneSpectrum (𝓞 D.host.F))) (c : EigSys D) : Submodule ℂ (MMap (R.MY 0)) :=
    28|   partDual R.θ (R.MY 0) (levS _ (R.βY 0) (R.dat0 R.triv)) (levChi _ (R.βY 0) (R.dat0 R.triv)) Sb c ⊓ R.EEat R.triv

[abbrev] GlobalTheory.IndefiniteRowSideFullHecke.LabelSettingScalars.EigSys  (Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/LabelSettingScalars.lean:20-21, dom=1)
    20| abbrev EigSys (D : D7) : Type := HeightOneSpectrum (𝓞 D.host.E) → List ℤ → ℂ

[abbrev] GlobalTheory.LFun.IsSysParamD  (Development/AbelianVarietyTheory/Definitions/Foundations/NotIsSplitOfIsInertAt.lean:438-440, dom=1)
   438| abbrev IsSysParamD (n : ℕ) (c : HeightOneSpectrum (𝓞 D.host.E) → List ℤ → ℂ) (B : Fam D.host.E) : Prop :=
   439|   IsSysParamOff D.sp.cm.sig n (S : Set _) c B

[theorem] GlobalTheory.LFun.isParamFunV_iff_isSysParamD_of_level  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/IsParamFunVIffIsSysParamDOfLevel.lean:43-48, dom=1)
    43| theorem isParamFunV_iff_isSysParamD_of_level (hJ : SphOff J χ Sb) {f : GA D V → ℂ} (h0 : f ≠ 0)
    44|     (hf : ∀ k ∈ J, ∀ g, f (g * k) = χ k * f g) {c : HeightOneSpectrum (𝓞 D.host.E) → List ℤ → ℂ}
    45|     (hc : ∀ P d R, Hecke₂ V J χ Sb P d R → heckeLin V R f = c P d • f) (B : Fam D.host.E) :
    46|     IsParamFunV V Sb f B ↔ IsSysParamD D Sb V.rank c B

[theorem] GlobalTheory.FinZeta.ParamBound.exists_param_bounded  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsSatakeParametersBoundedEigenfunction.lean:138-156, dom=25)
   138| theorem exists_param_bounded : ∀ (D : D7) (V : HSp D) (J : Set (GA D V)) (χ : GA D V → ℂ) (Sb : Finset (HeightOneSpectrum (𝓞 D.host.F))), SphOff J χ Sb → ∀ f ∈ bddAut V, f ≠ 0 → (∀ k ∈ J, ∀ g, f (g * k) = χ k * f g) → ∀ c : HeightOneSpectrum (𝓞 D.host.E) → List ℤ → ℂ, (∀ w d R, Hecke₂ V J χ Sb w d R → heckeLin V R f = c w d • f) → ∃ B : Fam D.host.E, IsParamFunV V Sb f B ∧ Bounded (above D.host.E (Sb : Set (HeightOneSpectrum (𝓞 D.host.F)))) B V.rank (((V.rank : ℝ) - 1) / 2)
```

Full verbatim `rhq.py` output for all 33 declarations of `rem:P6S5a.ledgerR05` and all unfolded sub-structures (`LevCh`, `LevCh.Is`, `IsGrp`, `IsFam`, `IsModels`, `IsChain`, `IsThP`, `DSModel`, `Com`/`Com.Is`, `Twist`/`Twist.Is`, `IsStage`, `IsStep`, `ForStepQ`, `IsWeilDatumO`, `IsCovolOne`, `SphOff`, `Hecke₂`, `IsMeasLevW`, `IsStepVecOf`, `zinv`, `idxQ`, `nrm2`, `Bridge.adInner`, `Mult.IsMultIP`) is preserved in `paper/tex/build/scratch_ref_stageC_P6_S5_a/blind_lean_notes.md`.

## PROOF REVIEW

No numbered theorem/lemma/proposition/corollary statement or proof was modified or added in Stage C. The only changed numbered environment is the non-Ledger source remark `rem:P6S5a.ledgerR05` (no proof block; no disguised outline; `0` open Ledger items).

## CHANGED OR ADDED RESULTS

- `rem:P6S5a.ledgerR05` (changed non-Ledger remark, lines 486--489; companion prose update at line 454): audited blindly against Lean and directly against target `.tex` definitions; pre-repair verdict `DEVIATION` (minor stale positional pointer `the paragraph before \cref{res:P6.S4.R05.L1}` on lines 454 and 487); repaired in place to point before `\cref{res:P6.S4.R05.D1}`.
- Compilation verified (`build_section.py --name P6_S5_a_stCref`): `OK`, 38 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character:` lines in `main.log`, `0` non-ASCII bytes, pure CRLF (`560/560`), `0` overfull boxes on edited lines.
