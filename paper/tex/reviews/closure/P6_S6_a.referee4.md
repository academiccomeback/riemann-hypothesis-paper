# Referee 4 report: P6_S6_a (independent check, 9 Dec 2026)

Scope: the twelve results changed or added since the edition of 2 Dec. Lean read blind with `rhq.py sig/src/file` before comparing with the printed text; every Lean name in the `\Lean` lines of the file (585 distinct names; 495 in the audited lines 283--864) is present in the declaration index; every `\cref` target of the file (300 references) exists in the file or in `label_index.tsv`. Per-declaration list (PROOF-READ / STATEMENT-READ): section "REFEREE 4" of `sections/P6_S6_a.evidence.md`.

Only one of the twelve results has a proof (`res:P6.S6.R08.L1`). The other eleven are definitions or remarks without proof environments.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S6.R08.D2 | GlobalTheory.Hk3.Core | DEVIATION | One symbol with two meanings. `pl` is the place map `Pl_0 -> Pl_f(E)`, but (c)(1) and (d)(2) also wrote the place compatibility as `v_0 = pl(sigma_0)`; in (d)(2) this is ill-typed. The Lean clause says the infinite place `v_0` of the family datum is the infinite place of LL given by `sigma_0`. The other clauses checked all matched: LevCh.Is 19, IsGrp 5, IsFam 8, IsModels 21, IsChain 11, IsThP 7, RealDat 56 fields, LevCh 17, Face 7, FamTie, CoefTie, CoefMapTie, SumChoice.co_is. | (c)(1) and (d)(2) now say "the infinite place v_0 of A is the infinite place of LL induced by sigma_0". |
| res:P6.S6.R08.D3 | Formalism.IndefR.WeilFull.RealAtO | EXACT | Everything checked matched: PairSetup, quadOp, halfTrJ, mCoef, nCoef, fCoord, PosF, the cross terms `alpha_S tr X_T - alpha_T tr X_S`, the LineAtExists guard, the nested AllSome in HasInfExp, the default of atTau and IsONBasis. | none |
| res:P6.S6.R08.D4 | Formalism.MainNotions.StandardLatticesGL3.oddE0 | DEVIATION | A Lean totality convention was left implicit. `sgStar` is `Classical.epsilon` of the stated property, so it is an arbitrary function when no function has the property. The page said "a chosen ... function". Everything else matched: all five conjuncts, `al` with `round = floor(.+1/2)`, `AA0 = b^{-1}`, the Iop index convention, OnB, LocBasis, LocForm and Mod1All. | Added "(if no such function exists, sigma*_Lambda is an arbitrary fixed function C -> C, as in the formalization)". |
| res:P6.S6.R08.D5 | GlobalTheory.FunObj.unfTerm | EXACT | About 90 declarations checked (list in the evidence file). The exponent of `aa(w)` is the exact complex quotient `r(b)r'(b)/4`, as printed. The pass-3 change to a floor was wrong; Stage C had already reverted it. | none |
| res:P6.S6.R08.D6 | GlobalTheory.FunObj.IsSquareConst | EXACT | Checked IsMatched, HasFlip, HasLocal, IsLocVec, flipAt, tensT, the routes, kerBig and kerSmall (arrow order and variables), translates, zdeg, SquareConv, RealMatch.Over and IsNatDatum. All match. | none |
| res:P6.S6.R08.L1 | GlobalTheory.RowTest.form_Th | EXACT | (a) is ChainVec.thDn_w and (b) is form_Th. The hypotheses (chain laws) and the composition orders match. | none |
| res:P6.S6.R08 | GlobalTheory.RowClaim.Big | EXACT | Checked: the 18 HidaSetting fields as (H1)--(H18), the quantifier order of Big, the 13 Choice fields, admissibility as Choice.Is, defPer, defTot, genPer, GenConv, IsTermVol, formTop and movedVec. The clauses changed in pass 3 also match: (H5), (H11), (H18) `R.βX = 1`, fullness (iii), `coef` in Q. | none |
| res:P6.S6.R08.D1 | GlobalTheory.ChiGrid.GridData | EXACT | (e): the nested `AllSome` in IsMeasLevW is equivalent to the printed "exist ... and for every such", with K an arbitrary subgroup. (f): FinDatum.z_supp, an idempotent sum of places where a_E or its conjugate has non-zero exponent. Normal and the odd-vacuum pointer to D4 are correct. | none |
| rem:P6.S6.R08.ledger | (remark "Note") | EXACT | The three groups of definitions listed in the 2 Dec Ledger are now on the page: D2--D6, P14.S2.R30ba.D1 (a) and P11.S5.R07.D1 (b), checked as above. The pointers are correct. | none |
| res:P6.S6.R10a.D1 | GlobalTheory.FunObj.listedWt | EXACT | Checked listedWt, wt, wtOf, WtOK, nuEnd, Interlace, SameShift, ReadOK, IsFunForm, dualSubst (the adjugate index order), formC, psiC and SumChoice.co_is for the new pointer in (h), and aaVac. | none |
| res:P6.S6.R10a | GlobalTheory.RowTest.ConvK | EXACT | Checked the 11 SumOK fields, vCore with its epsilon choice function, classSum, invGam, sAA, vSum and vPair. The `aa(w)` exponent `r(b)r'(b)/4` is the exact quotient. The new pointers in (c) and (d) are correct. | none |
| rem:P6.S6.R10a.ledger | (remark "The components of ...") | EXACT | Pointers are correct; it is not a Ledger. | none |

Verbatim Lean for the two DEVIATIONs:

```lean
[structure] Formalism.IndefR.Links.RealDat  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:516-623, dom=1)
   518|   hv0 : A.v0 = InfinitePlace.mk D.what₂.embLL
   522|   pl : Pl0 → Pl D.host.E
[structure] Formalism.IndefR.Bridge.FamTie  (Formalism/LocalToGlobal/IndefiniteReal/BridgeTie.lean:79-104, dom=1)
    90|   v0 : A.v0 = InfinitePlace.mk D.what₂.embLL
```

```lean
[def] Formalism.MainNotions.TaylorLogMetric.sgStar  (Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/IsDiscriminantTwelfthRootOfIdealLattice.lean:238-241, dom=1)
   238| def sgStar (Λ : AddSubgroup ℂ) : ℂ → ℂ :=
   239|   Classical.epsilon (fun G : ℂ → ℂ => Differentiable ℂ G ∧ deriv G 0 = 1 ∧ (∀ z, G (-z) = -G z) ∧
   240|     ∀ ω ∈ Λ, ∀ z, U1 Λ ω G z = (if ω / 2 ∈ Λ then 1 else -1) * G z)
```

The `aa(w)` exponent (D5 (e), R10a (d)) is an exact division in C, not a floor:

```lean
[def] GlobalTheory.FunObj.aaScalar  (Development/AbelianVarietyTheory/Definitions/Divisors/InvVolConjLevelOne.lean:142-145, dom=1)
   143|   (aaTerm W w).coef * (aaTerm W w).datum 0 0 * ((oppositePath D.R.m).map fun b =>
   144|     apow (genAt w D.host.AAbar / genAt w D.host.AA) (((bareGrid w).rank b.src * (bareGrid w).rank b.tgt : ℕ) / 4)).prod
[theorem] GlobalTheory.FunObj.path_apow_pow  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/FlatIntegrableAaVacOfConductor.lean:88-129, dom=6)
   100|   have hsum : ((oppositePath D.R.m).map fun b => ((P b : ℕ) : ℂ) / 4).sum = ((((oppositePath D.R.m).map P).sum : ℕ) : ℂ) / 4 := by
```

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S6.R08.L1 | SOUND | none | Checked against the Lean proofs `form_Th` -> `ChainVec.rowForm_Th` -> `ChainVec.thDn_w` -> `ChainVec.dnFrom_dnVec` (pasted below). Outline test: (i) The induction for `dnFrom/dnVec` is written out on the page. Its single external input is (C9), i.e. the integral identity of `res:P6.S3.R01`~(11), which is `IsIo.eq`: `liftInt ... (F v) g = (io F)(It(pol) v) g`. (ii) Part (a) uses (C10) and the definitions of `thDn_mu` (D2 (i)) and of `w` and `lift_mu` (D1 (g)). The composition orders agree with the Lean recursions: `dnFrom (n+1) = dnFrom n o io n` gives `io_Y(0) o ... o io_Y(m-2)`, and `dnVec (n+1) = dnVec n o ItY n (polY n)`. (iii) Part (b) uses (C11) (= `chain_Th`) and the identity `lift(postOn e0 (lift.symm T)) = e0 o T`, which is proved on the page via pure tensors. No step is asserted without argument. The only step left implicit is unwinding `dnFun_{m-1}(phi_{m-1}) = phi_0 = lift_mu(y)`, which follows directly from the two recursions printed together. Since `m >= 2` (`D.R.two_le_m`), the `m-1` truncation does not arise. | none |
| res:P6.S6.R08, .D1--.D6, res:P6.S6.R10a.D1, res:P6.S6.R10a | SOUND (no proof) | none | These are definitions with no proof environment. Their few inline claims were recomputed and hold: `rk^top(j)+(m-1-j)=rk(m,j)`; the closure in `RootEx.N` equals the printed set (the set is closed under products and inverses); `blockLat`, `latA` and the dual give the printed `Lambda_{P,e}`; `invFourierSum(psi^{-1})` gives the printed `psi_k(<T, varpi^{-e} S>)`. | none |
| rem:P6.S6.R08.ledger, rem:P6.S6.R10a.ledger | SOUND (remarks) | none | The pointers are correct. | none |

Lean of the proof (pasted from `rhq.py src`):

```lean
[theorem] GlobalTheory.RowTest.form_Th  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:252-254, dom=1)
   252| theorem form_Th (h : R.IsChain) (t : T) (x : (R.HX t).H) : ch.form (R.Th t x) = R.e0 (ch.cv.lift t x) :=
   253|   ch.cv.rowForm_Th h t x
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

## LEDGER REMARKS

- The file has no remark titled "Ledger", either before or after this review.
- The 2 Dec Ledger `rem:P6.S6.R08.ledger` covered three groups of definitions: realisation data and core laws; the e_0 of the type record and the oscillator operator; the local unfolding model, odd vacua and square constants. Pass 3 replaced it with a one-sentence "[Note]" under the same label. I checked that every item is now on the page:
  - D2 against Core and its six law groups, RealDat, LevCh, Face, FamTie and SumChoice;
  - D3 against RealAtO;
  - D4 against oddE0;
  - D5 against unfTerm, unfSupport, FlatIntegrable, Tflip and aaScalar;
  - D6 against IsSquareConst;
  - `res:P14.S2.R30ba.D1`~(a) for FamIn and `res:P11.S5.R07.D1`~(b) for `NTypes.e0`, as cited.
- Nothing needed restoring, and no inherited item remains open.
- The chain-vector identity that the Stage C pass added as `res:P6.S6.R08.L1` is proved on the page (see PROOF REVIEW).

## CHANGED BY THE REFEREE

res:P6.S6.R08.D2
res:P6.S6.R08.D4

## REQUESTS TO OTHER FILES

- None required.
- Optional cleanup: `P6_S5_a.tex`, `P6_S9_c.tex` and `P16_S15.tex` still cite `rem:P6.S6.R08.ledger` (Grep of 9 Dec). That label is now a non-Ledger "[Note]". Those citations could point directly to `res:P6.S6.R08.D2`--`.D6`, but the current references resolve and are correct.
- Any other file that copied the notation `v_0 = pl(sigma_0)` from `res:P6.S6.R08.D2` should use "the infinite place of LL induced by sigma_0" instead. A Grep of `sections/` found no other occurrence.
