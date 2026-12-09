# Stage C Blind-Unfolding Referee Report — `P6_S4_a`

- **Section file**: `E:/Riemann Hypothesis/paper/tex/sections/P6_S4_a.tex`
- **Blind Lean notes**: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageC_P6_S4_a/blind_lean_notes.md` (written before reading `P6_S4_a.stageC.md`, `STAGE C` in `P6_S4_a.evidence.md`, or the printed statements/remarks in `P6_S4_a.tex`)
- **Integrity check** (`before_stageC/P6_S4_a.tex` vs `sections/P6_S4_a.tex`): `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines. Only two lines were edited by Stage C: line 398 (prose *Real data* paragraph) and line 689 (`rem:P6.S4.R03.ledger`).
- **Compile verification** (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S4_a.tex" --name P6_S4_a_stCref`): OK, 61 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character:` lines in `main.log`, `0` non-ASCII bytes, pure CRLF (`857`/`857`), `108`/`108` unique `\cref` targets resolved locally or in `label_index.tsv`, `0` overfull boxes near edited lines.

---

## STATEMENT AUDIT

| Label | Kind | Verdict (before repair) | Severity | Summary |
|---|---|---|---|---|
| `rem:P6.S4.R03.ledger` | remark (line 688) | **`EXACT`** | none (0 blockers, 0 majors, 0 minors) | Non-Ledger `[Note]` remark preserving `\label{rem:P6.S4.R03.ledger}`. Item~(i) accurately records that `res:P6.S4.R03.L6`--`L11` and `res:P6.S4.R03.L5` provide the complete proof of `res:P6.S4.R03.L5` (Stage~2 frame/system/level theta-span and Stage~1 adelic passage). Item~(ii) accurately cites `res:P6.S4.R05.D1`, `res:P6.S4.R05.D2` (with `res:P0.S2.R04d`), `res:P6.S4.R05.D3` for family data, faces, real data, all six core law groups, standing conditions `(G1)`--`(G7)`, and full Weil representations, and `res:P6.S6.R08.D2`, `res:P6.S6.R08.D3` (together with `res:P14.S2.R30ba.D1`~(a) and `res:P11.S5.R07.D1`~(b)) for real data, core laws, and the real-place oscillator condition. |

### Companion prose check (line 398, *Real data* paragraph)
- **Minor defect repaired in place**: Stage C placed `and \cref{res:P6.S6.R08.D3}` after the closing em-dash (`...are unfolded in full in \cref{res:P6.S4.R05.D1} and \cref{res:P6.S4.R05.D2}~(G1)--(G2)---...---and likewise in \cref{res:P6.S6.R08.D2}~(a)--(j) and \cref{res:P6.S6.R08.D3}`), inaccurately pairing `res:P6.S6.R08.D3` (which unfolds only the real-place oscillator condition `Formalism.IndefR.WeilFull.RealAtO`) with real data and core laws. Repaired line 398 in place so `res:P6.S6.R08.D2}~(a)--(j)` (together with `res:P14.S2.R30ba.D1}~(a)` and `res:P11.S5.R07.D1}~(b)`) pairs cleanly with `res:P6.S4.R05.D1` and `res:P6.S4.R05.D2}~(G1)--(G2)`, while `(G3)`--`(G7)` (including `res:P0.S2.R04d`) points to `res:P6.S4.R05.D2}~(G3)--(G7)`, full Weil representations point to `res:P6.S4.R05.D3`, and the real-place oscillator condition points specifically to `res:P6.S6.R08.D3`.

### Verification of cross-referenced definitions and `NEEDS_WRITER.md` rows (lines 43--48)
Every definition cited in `rem:P6.S4.R03.ledger`~(ii) and line 398 was checked directly in its target section file and field-by-field against verbatim Lean output:
- `res:P6.S4.R05.D1` (`P6_S4_b.tex:109-133`): unfolds `FamIn`/`CSD` `(a)`, `Face` `(b)`, `CoefA`/`HMod`/`FormsL` `(c)`, `LevCh` (17 fields) + level envelopes `(d)`, `Bridge.FamReal` `(e)`, and `RealDat` (56 additional fields) `(f)`.
- `res:P6.S4.R05.D2` (`P6_S4_b.tex:135-206`): unfolds `LiftRows.Given` and `Hk3.Core` as `(G1)`--`(G7)`: `(G1)` all 19 fields of `LevCh.Is`; `(G2a)` all 5 of `IsGrp`; `(G2b)` all 8 of `IsFam` + all 12 of `Bridge.FamTie`; `(G2c)` all 21 of `IsModels`; `(G2d)` all 11 of `IsChain`; `(G2e)` all 7 of `IsThP`; `(G3)` `ParameterChoice'` citing `res:P0.S2.R04d` (`P0_S2_b.tex:8`, 23 constants and 65 conditions `(P1)`--`(P65)`); `(G4)` `IsAbsIrrChar`; `(G5)` `GoodTypes`; `(G6)` `FWT.QGuard`/`QHalf`; `(G7)` `lamAt` gap.
- `res:P6.S4.R05.D3` (`P6_S4_b.tex:208-234`): unfolds `IsWeilFull` (`(W1)` `IsWeilDatumO`, `(W2)` `SphInertAtO`, `(W3)` `RealAtO`) and `RealDat.FullP` (`(W)`).
- `res:P6.S6.R08.D2` (`P6_S6_a.tex:357-469`) and `res:P6.S6.R08.D3` (`P6_S6_a.tex:471-496`), together with `res:P14.S2.R30ba.D1`~(a) (`P14_S2_i.tex:358-406`), `res:P11.S5.R07.D1`~(b) (`P11_S5_c.tex:11-32`), and `res:P6.S6.R08`~(a)(H11)--(H12): unfold `FamIn`, `LevCh`, `Face`, `RealDat`, `Bridge.FamTie`, all six core law groups `(L1)`--`(L19)` and `(G1)`--`(P7)`, and `WeilFull.RealAtO`; `rem:P6.S6.R08.ledger` (`P6_S6_a.tex:612-614`) is already closed as a `[Note]` remark.
- All six `NEEDS_WRITER.md` rows assigned to `P6_S4_a` (lines 43--48) are genuinely `ALREADY_SATISFIED`.

### Verbatim `rhq.py` Evidence

```lean
[theorem] GlobalTheory.AdSpan.range_thF  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaSpanAndGoodRange.lean:319-330, dom=1001)
   319| theorem range_thF (hP : GlobalTheory.Published.CuspRapidDecay) (hsz : GlobalTheory.IndefiniteRowSideFullHecke.ThetaTranslateSize.SizeOK D) (hL : R.toLevCh.Is A.μ0) (hF : R.IsFam)
   320|     (hM : R.IsModels) (hT : R.IsThP) (i : Fin D.R.m) (t : T0) : LinearMap.range (R.thF i t) = R.Wall i (sg0 D A) := by
   321|   refine le_antisymm (by rintro _ ⟨x, rfl⟩; exact hT.thF_mem i t x) fun T hTm => ?_
   322|   obtain ⟨v, hv, u, w₀, huv, -, hΔ⟩ := GlobalTheory.IoExtremal.ioExt D G Pl0 T0 A Ks R hL hF hM hT i
   323|   obtain rfl : v = fun ρ => (u ρ : (R.MW i (sg0 D A)).sm ρ) := (funext huv).symm
   324|   refine mem_range_of_value (R.thF i t) (R.HW i (sg0 D A)).e (evAtVec _ fun ρ => u ρ) _ (hM.HW i (sg0 D A)).2.1 (hT.thF_mem i t)
   325|     (fun y hy => eq_zero_of_value _ _ _ _ _ (hM.HW i (sg0 D A)).2.2 _ (fun τ => (hv τ).1) y hy) _ ?_ T hTm
   326|     (value_mem_span R hP hsz hL hM hT i t u w₀ hv hΔ T hTm)
   327|   rintro _ ⟨h, _, ⟨w, rfl⟩, rfl⟩
   328|   obtain ⟨x, hx⟩ := GlobalTheory.T.thetaSeries_eq_thetaLift_definiteGroup_form D G Pl0 T0 A Ks R hL hM hT i t h w
   329|   exact ⟨x, funext (hx u)⟩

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

[structure] Formalism.IndefR.Bridge.FamTie  (Formalism/LocalToGlobal/IndefiniteReal/BridgeTie.lean:79-104, dom=1)
    79| structure FamTie {A : FamIn D.what₂.LL G Pl0 T m} {cR : CoefDat D D.sp.X'} {cL : ∀ i : Fin m, CoefDat D (D.sp.V ((i : ℕ) + 1))}
    80|     {lR : ∀ t, LevEnv D D.sp.X' (A.ok t × ℕ)} {lL : ∀ (i : Fin m) t, LevEnv D (D.sp.V ((i : ℕ) + 1)) (A.ok t × ℕ)}
    81|     (B : FamReal D A cR cL lR lL)
    82|     (pl : Pl0 → Pl D.host.E) (S : Set (Pl D.host.E)) (Qt : T → Finset (Pl D.host.E))
    83|     (tauL : D.what₂.Tau → (D.host.E →+* D.what₂.LL))
    84|     (lamR : D.what₂.Tau → DomWeight D.sp.X'.rank)
    85|     (lamL : ∀ (i : Fin m), D.what₂.Tau → DomWeight (D.sp.V ((i : ℕ) + 1)).rank)
    86|     (gramR : Matrix (Fin D.sp.X'.rank) (Fin D.sp.X'.rank) D.host.E)
    87|     (c0R : VV D.what₂.LL lamR →ₛₗ[D.what₂.embLL] cR.W)
    88|     (c0L : ∀ i : Fin m, VV D.what₂.LL (lamL i) →ₛₗ[D.what₂.embLL] (cL i).W) : Prop where
    89|   ranks : m = D.R.m ∧ A.r = D.R.r ∧ A.t = D.R.t
    90|   v0 : A.v0 = InfinitePlace.mk D.what₂.embLL
    91|   tauL_ok : ∀ τ, D.what₂.embLL.comp (tauL τ) = Formalism.BasicNotions.TH.tauE D τ
    92|   pl_inj : Function.Injective pl
    93|   q : ∀ P, A.q P = Nat.card (kP (pl P))
    94|   S_fin : S.Finite
    95|   ok : ∀ t P, P ∈ A.ok t ↔ SplitOff (pl P) (S ∪ (Qt t : Set (Pl D.host.E)))
    96|   gramR_eq : gramR = D.sp.X'.gram ∨ gramR = -D.sp.X'.gram
    97|   mapR : CoefMapTie D.sp.X' cR c0R (rhoV tauL lamR)
    98|   mapL : ∀ i : Fin m, CoefMapTie (D.sp.V ((i : ℕ) + 1)) (cL i) (c0L i) (rhoVr tauL (lamL i))
    99|   coefR : ∀ t, CoefTie D.sp.X' cR (B.R t).pres lamR c0R (pairV tauL lamR gramR) (nabAt tauL lamR) (delAt tauL lamR)
   100|   coefL : ∀ (i : Fin m) t, CoefTie (D.sp.V ((i : ℕ) + 1)) (cL i) (B.L i t).pres (lamL i) (c0L i)
   101|     (pairVr tauL (lamL i)
   102|       (if D.sp.Vneg ((i : ℕ) + 1) then -(D.sp.V ((i : ℕ) + 1)).gram else (D.sp.V ((i : ℕ) + 1)).gram))
   103|     (nabAtr tauL (lamL i)) (delAtr tauL (lamL i))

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

[structure] Formalism.IndefR.WeilFull.IsWeilFull  (Formalism/LocalToGlobal/IndefiniteReal/WeilFull.lean:54-59, dom=1)
    54| structure IsWeilFull (ψ : AddChar (AF D.host.F) ℂ) (S T : HSp D) (χS χT : (AE D)ˣ →* Circle)
    55|     (om : GA D S × GA D T →* Module.End ℂ (WO S T → ℂ)) : Prop where
    56|   datum : IsWeilDatumO ψ S T χS χT om
    57|   inert : SphInertAtO ψ S T χS χT om
    58|   real : RealAtO ψ S T χS χT om
```

---

## PROOF REVIEW

- `rem:P6.S4.R03.ledger` is a non-Ledger `[Note]` remark (no proof environment of its own). We independently checked its claim~(i) against the printed statements and proofs of `res:P6.S4.R03.L6`--`L11`, `res:P6.S4.R03.L5`, and `res:P6.S4.R03` (`P6_S4_a.tex:439-686`) and against the Lean proof pipeline (`SW.kernel_identity`, `SW.kern_reproducing`, `SW.SpanMain.theta_span`, `SW.level_theta_span`, `T.mem_span_thetaSeries_of_boundedHolomorphic`, `AdSpan.span_std`, `AdSpan.span_any`, `AdSpan.value_mem_span`, `AdSpan.range_thF`, `IoExtremal.ioExt`):
  - Every proof in `res:P6.S4.R03.L1`--`L11` and `res:P6.S4.R03` is a complete, genuine mathematical argument (no disguised outlines; `res:P6.S4.R03.L6` Step~3 cites `res:A.5.4` for definite Weil--Siegel and also outlines the Lean inductive contraction proof; `GlobalTheory.IoExtremal.ioExt` line 407 discards `hF : R.IsFam`, confirming line 399).
  - None of the proofs in `P6_S4_a.tex` were weakened or altered by Stage C, and restoring a Ledger remark is unnecessary: `rem:P6.S4.R03.ledger` legitimately remains a closed `[Note]` remark.

---

## CHANGED OR ADDED RESULTS

- `rem:P6.S4.R03.ledger` (changed by Stage C; verified `EXACT`, unchanged by referee)
- Prose edit only (not a numbered result): `P6_S4_a.tex` line 398 (*Real data* paragraph), clarified cross-reference grouping for `res:P6.S6.R08.D3`.
