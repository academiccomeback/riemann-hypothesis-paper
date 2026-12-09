# Stage C Editorial Backlog Report: `P6_S6_a`

## SUMMARY

Processed all 11 assigned `NEEDS_WRITER.md` rows (lines 50--60) for `P6_S6_a.tex` after verifying every item against Pass 3 (`P6_S6_a.tex`, `P6_S6_b.tex`, `P6_S7_c.tex`, `P6_S7_d.tex`, `P6_S9_c.tex`) and verbatim `rhq.py` Lean source output.

- **1 row written (`WRITTEN`):** Line 52 (`P6_S7_d` p1) — added and completely proved new lemma `res:P6.S6.R08.L1` (*The chain-vector identity*, first Lean root `GlobalTheory.RowTest.form_Th`, proving `ChainVec.dnFrom_dnVec`, `ChainVec.thDn_w`, `ChainVec.rowForm_Th`, and `RowTest.form_Th` from the chain laws `(C9)`--`(C11)` of `res:P6.S6.R08.D2`~(i)); the signature axiom in the same row was already in `res:P6.S6.R08.D1`~(c).
- **10 rows already satisfied (`ALREADY_SATISFIED`):** Lines 50, 51, 53--60 were already unfolded in Pass 3 (`res:P6.S6.R08.D2`--`D6`, plus `res:P6.S6.R10b.D2` in `P6_S6_b.tex` for `GlobalTheory.Grid.GridPre(.Is)`). During Lean verification of `res:P6.S6.R08.D5` (Row 2, line 51), we also caught and repaired a genuine statement error introduced in Pass 3: in `GlobalTheory.FunObj.aaScalar`, `apow ... (((bareGrid w).rank b.src * (bareGrid w).rank b.tgt : ℕ) / 4)` performs exact complex division by `4` (not `Nat.div`), as confirmed by `GlobalTheory.SplitFlip.apow` (`z : ℂ`) and `GlobalTheory.FunObj.path_apow_pow`; both `res:P6.S6.R08.D5`~(e) and `res:P6.S6.R10a`~(d) were corrected from `\floor{.../4}` to `.../4`. Helpful local `\cref` pointers were added in `res:P6.S6.R10a`~(c), `rem:P6.S6.R08.ledger`, and `rem:P6.S6.R10a.ledger`.
- **Compilation:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_a.tex" --name P6_S6_a_stC` succeeded cleanly (`OK`, 61 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character:` lines, 7 pre-existing overfull boxes > 10pt, 0 overfull boxes in added material, 63/63 references resolved against local labels and `label_index.tsv`, 16/16 new `\Lean` names verified, pure 7-bit ASCII, LF line endings preserved).

## ROW DISPOSITIONS

| Row line | Request | Disposition | Labels / Notes |
|---|---|---|---|
| 50 | define objects of R10c.Ledger; grids of a real datum (`GridPre`) | `ALREADY_SATISFIED` | `res:P6.S6.R08.D1`, `res:P6.S6.R08.D2`~(c),(h),(i) (`RealDat.thDn`), `res:P6.S6.R08.D5`~(b) (`FlatIntegrable`), `res:P6.S6.R08.D6`, `res:P6.S6.R10a.D1`, `res:P6.S6.R10a`; `GlobalTheory.Grid.GridPre(.Is)` unfolded in `res:P6.S6.R10b.D2` (`P6_S6_b.tex`, pointer added in `rem:P6.S6.R08.ledger`) |
| 51 | ordinary-maths local grid model | `ALREADY_SATISFIED` | `res:P6.S6.R08.D5` (`unfTerm`, `unfSupport`, `flatTensor`, `moved`, `Reps.through`, `stair`, `givenLevel`, `givenDatum`, `Tflip`, `SplitFlip`, `RootEx`, `StepData`); repaired exact-division exponent `r(b)r'(b)/4` in `aaScalar` in `res:P6.S6.R08.D5`~(e) and `res:P6.S6.R10a`~(d) |
| 52 | signature axiom; chain-vector identity as axiom | `WRITTEN` | Signature axiom already in `res:P6.S6.R08.D1`~(c) ((V1), (V3), negative index); chain-vector identity `form(Theta_mu(y)) = e_0(lift_mu(y))` written and proved in full as `res:P6.S6.R08.L1` (`GlobalTheory.RowTest.form_Th`, `ChainVec.rowForm_Th`, `ChainVec.thDn_w`, `ChainVec.dnFrom_dnVec`) |
| 53 | `unfTerm`; place models and vacua of the normal datum; normalised Fock compositions | `ALREADY_SATISFIED` | `res:P6.S6.R08.D1`~(f), `res:P6.S6.R08.D4`, `res:P6.S6.R08.D5`~(b),(d), `res:P6.S6.R10a.D1`~(f),(g) (`fockComp`, `Normal.kkMap`, `colMap`, `rowMap`) |
| 54 | (H2), (H11), real datum in ordinary maths | `ALREADY_SATISFIED` | `res:P6.S6.R08`~(a) ((H2), (H11) citing `res:P11.S5.R07.D1`~(b)), `res:P6.S6.R08.D2`~(a)--(c) (`FamIn` citing `res:P14.S2.R30ba.D1`~(a), `LevCh` all 17 fields, `Face` all 7 fields, `RealDat` all 56 fields) |
| 55 | unfold model conditions and core condition of a real datum | `ALREADY_SATISFIED` | `res:P6.S6.R08.D2`~(e)--(j) (`GlobalTheory.Hk3.Core`: `LevCh.Is` 19 clauses, `IsGrp` 5, `IsFam` 8, `IsModels` 21, `IsChain` 11, `IsThP` 7) |
| 56 | same as P6_S6_b p1 | `ALREADY_SATISFIED` | Same as row line 50 |
| 57 | local grid model; (N1)--(N4) of standard and normal data | `ALREADY_SATISFIED` | `res:P6.S6.R08.D1`~(f) (`Std`, `Normal`, `FinDatum`, giving (N1)--(N4)), `res:P6.S6.R08.D4`, `res:P6.S6.R08.D5` |
| 58 | take over `levTop`, `iv_{w,j}` | `ALREADY_SATISFIED` | `res:P6.S6.R08`~(b), `res:P6.S6.R08.D1`~(f) (`prodLev`), `res:P6.S6.R08.D5`~(b)--(d) (`invVol`, `conjLevel`, `symPr`, `givenLevel`, `stair`, `Reps.through`); explicit pointers added in `res:P6.S6.R10a`~(c) |
| 59 | `unfTerm`, `Normal` (`vac`, `vec`, local functions, place-model clause), edge characters | `ALREADY_SATISFIED` | `res:P6.S6.R08.D1`~(f), `res:P6.S6.R08.D4`, `res:P6.S6.R08.D5`~(a),(b),(d) (`blockChar`, `kappa`, `nu`, `edgeFactor`, `charFactor`, `unfTerm`) |
| 60 | print model laws `(L_E)`, `(L_Gamma)`, `(L_Theta)`, `(L_X)` in real datum | `ALREADY_SATISFIED` | `res:P6.S6.R08.D2`~(c)(ii) (`ActTie`), (f)(G1) (`grp_red_R`), (h)(M8),(M10),(M12) (`models_HE`, `models_gE`, `models_jX`), (i)(C11) (`chain_Th`) |

### Verbatim `rhq.py` evidence

#### New lemma `res:P6.S6.R08.L1` (`GlobalTheory.RowTest.form_Th`)

```lean
[theorem] GlobalTheory.RowTest.form_Th  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:252-254, dom=1)
   252| theorem form_Th (h : R.IsChain) (t : T) (x : (R.HX t).H) : ch.form (R.Th t x) = R.e0 (ch.cv.lift t x) :=
   253|   ch.cv.rowForm_Th h t x

[theorem] GlobalTheory.RowTest.ChainVec.rowForm_Th  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:104-109, outside-cone)
   104| theorem rowForm_Th (h : R.IsChain) (t : T) (x : (R.HX t).H) : rowForm R d.w (R.HE.e (R.Th t x)) = R.e0 (d.lift t x) := by
   105|   have e : PiTensorProduct.lift (Mult.postOn (R.MY 0) R.e0 (PiTensorProduct.lift.symm (R.thDn t x))) = R.e0 ∘ₗ R.thDn t x := by
   106|     ext v
   107|     simp [Mult.postOn]
   108|   rw [h.Th, rowForm, e, LinearMap.comp_apply, d.thDn_w h]

[theorem] GlobalTheory.RowTest.ChainVec.thDn_w  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:100-103, outside-cone)
   100| theorem thDn_w (h : R.IsChain) (t : T) (x : (R.HX t).H) : R.thDn t x d.w = d.lift t x :=
   101|   (d.dnFrom_dnVec h.ioY t _ le_rfl _ _).trans
   102|     (congrArg (d.dnFun t _) (funext fun g => ((h.ioX t).eq _ d.polX d.v g).symm))

[theorem] GlobalTheory.RowTest.ChainVec.dnFrom_dnVec  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:94-99, outside-cone)
    94| theorem dnFrom_dnVec (h : R.chain_ioY) (t : T) : ∀ n, n ≤ D.R.m - 1 → ∀ (F : R.CC t n) (v : SmT (R.MY n)),
    95|     (Lift.dnFrom (R.CC t) (R.ioY t) n F).1 (d.dnVec n v) = d.dnFun t n (F.1 v)
    96|   | 0, _, _, _ => rfl
    97|   | n + 1, hn, F, v => (dnFrom_dnVec h t n (by omega) (R.ioY t n F) (R.ItY n (d.polY n) v)).trans
    98|       (congrArg (d.dnFun t n) (funext fun g => ((h t n hn).eq F (d.polY n) v g).symm))
```

#### Exact-division repair in `res:P6.S6.R08.D5`~(e) and `res:P6.S6.R10a`~(d) (`GlobalTheory.FunObj.aaScalar`)

```lean
[def] GlobalTheory.SplitFlip.apow  (Development/AbelianVarietyTheory/Definitions/Divisors/RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:13-14, dom=1)
    13| def apow (x : kˣ) (z : ℂ) : ℂ := ((nabs k x : ℝ) : ℂ) ^ z

[def] GlobalTheory.FunObj.aaScalar  (Development/AbelianVarietyTheory/Definitions/Divisors/InvVolConjLevelOne.lean:142-145, dom=1)
   142| def aaScalar (w : Pl D.host.E) : ℂ :=
   143|   (aaTerm W w).coef * (aaTerm W w).datum 0 0 * ((oppositePath D.R.m).map fun b =>
   144|     apow (genAt w D.host.AAbar / genAt w D.host.AA) (((bareGrid w).rank b.src * (bareGrid w).rank b.tgt : ℕ) / 4)).prod

[theorem] GlobalTheory.FunObj.path_apow_pow  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/FlatIntegrableAaVacOfConductor.lean:88-106, dom=6)
    88| theorem path_apow_pow (w : Pl D.host.E) : ∃ n : ℤ, ((oppositePath D.R.m).map fun b =>
    89|     apow (genAt w D.host.AAbar / genAt w D.host.AA)
    90|       (((bareGrid w).rank b.src * (bareGrid w).rank b.tgt : ℕ) / 4)).prod =
    91|       (resCard (Kw w) : ℂ) ^ ((n : ℂ) / 2) ∧ ...
   100|   have hsum : ((oppositePath D.R.m).map fun b => ((P b : ℕ) : ℂ) / 4).sum = ((((oppositePath D.R.m).map P).sum : ℕ) : ℂ) / 4 := by
```

#### Verification of `ALREADY_SATISFIED` definitions (`invVol`, `unfTerm`, `FlatIntegrable`, `thDn`, `GridPre`)

```lean
[def] GlobalTheory.FunObj.FlatIntegrable  (Development/AbelianVarietyTheory/Definitions/Divisors/FlatTensorVacuum.lean:283-285, dom=1)
   283| def FlatIntegrable (T : G.Args → ℂ) : Prop :=
   284|   ∀ g x y, Integrable (flatIntegrand hs ψ (moved G true g T) x y) (varsVol G ν)

[def] GlobalTheory.FunObj.unfTerm  (Development/AbelianVarietyTheory/Definitions/Divisors/FlatTensorVacuum.lean:288-293, dom=1)
   288| def unfTerm (β : Cosets hs J) : UnfTerm G where
   289|   coef := ∏ i : Fin (G.m - 2), invVol (conjLevel hs J (ρ.elt β) (j := i + 1) (by omega))
   290|   datum := flatTensor hs ψ ν (moved G keep (ρ.elt β) T)
   291|   pr _ _ hj := symPr (conjLevel hs J (ρ.elt β) hj)
   292|   row i := J (i, G.m)

[def] GlobalTheory.FunObj.invVol  (Development/AbelianVarietyTheory/Definitions/Divisors/FlatTensorVacuum.lean:90-92, dom=1)
    90| def invVol (C : Subgroup (GL (n ⊕ Fin c) k)) : ℚ :=
    91|   (C.relIndex (symN k n c ⊓ KO k _) : ℚ) / (KO k _).relIndex (symN k n c ⊓ C)

[def] Formalism.IndefR.Links.RealDat.thDn  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:652-655, dom=1)
   652| def thDn (t : T) : (R.HX t).H →ₗ[ℂ] (SmT (R.MY 0) →ₗ[ℂ] (GA D (Yc D 0) → ℂ)) :=
   653|   (R.CC t 0).subtype ∘ₗ Lift.thetaDn (R.CC t) (R.ioY t) (D.R.m - 1) ∘ₗ R.ioX t ∘ₗ
   654|     (R.cX.toMap R.prX ∘ₗ (R.HX t).e).rangeRestrict
```

## CHANGED OR ADDED RESULTS

res:P6.S6.R08.D5
res:P6.S6.R08.L1
res:P6.S6.R10a

## LEDGER IMPACT

None (`P6_S6_a.tex` already had 0 Ledger remarks before Stage C and still has 0 after Stage C; the non-Ledger `[Note]` remark `rem:P6.S6.R08.ledger` and explanatory remark `rem:P6.S6.R10a.ledger` were updated with cross-reference pointers to `res:P6.S6.R08.L1` and `res:P6.S6.R10b.D2`).
