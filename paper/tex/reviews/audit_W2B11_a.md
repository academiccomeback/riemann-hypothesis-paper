# Statement audit W2B11_a (P11_S5_d, results of the R10b chain)

Scope: the seven results listed for this batch, as they stood on 2 Dec 2026 after the second closing pass
(all seven are in the batch for reason (1): changed or added by the closing pass; none of them was
corrected by an FA6 audit: `audit_FA6_02.md` concerns `res:P6.S6.R10b`, not `res:P11.S5.R10b`).
Lean source: `E:/Riemann Hypothesis/lean-archive/lean/src` (read through `rhq.py` / `rhx.py`).
Build after the edits: `build_section.py ... --name P11_S5_d_audit`: OK, 27 pages, 0 undefined control sequences,
0 multiply defined labels (135 undefined references to other files, expected).

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P11.S5.R10b.L1 | `GlobalTheory.T.thetaLocal_a_conditions_of_jumpsCard` | EXACT | Hypotheses `ThetaLocalInputsAlt`, `CharacterChoiceData hL D`, `JumpsCard` and conclusion `RowsAAlt D` (10 fields) match. Remark only: "the classical inputs named in R10b" also covers Harish-Chandra finiteness and rapid decay, which this root does not use (extra hypotheses; statement only weaker). | none |
| res:P11.S5.R10b.L2 | `GlobalTheory.T.nonempty_join_of_agree` | DEVIATION | Conclusion described the first component of a join as "an invariant form on M^t_{mu_i,j_i}"; Lean `MtForm D P.M i` is a group-invariant positive definite Hermitian form on the algebraic modular forms of the weight of i (functions on GL_{n_V}(A_f)) whose pull-back by the realisation `(M.loc i).real` is the inner product of M^t. M^t carries no group action, so "invariant form on M^t" names a different object. | Statement: the form is now described as a group-invariant positive definite Hermitian form on the algebraic modular forms of the weight of i which induces the inner product of M^t_{mu_i,j_i} through the realisation given by the type family. Proof unchanged (still valid). |
| res:P11.S5.R10b.L3 | `GlobalTheory.T.b_conditions_pairLift_splitBC_repOfLoc_of_a` | DEVIATION | (BC) = `SumRepresentations.adm1 D` was called "the first admissibility condition of the linked inputs"; the linked inputs (`LinkedInputs`/`LinkedDataNamed`) contain no such field; `adm1` is the first admissibility condition of the sum of representations (as Step 4 of R10b says). Mathematical content of (BC) unchanged. Otherwise exact; the hypothesis "the localisation scalars exist" is a correctly proved stronger form of Lean's `LamPos D mu_i j_i` (which fixes the reals lambda'_{mu,j,sigma} of the rows datum): the only use of `LamPos` in the Lean proof (`latticesB_closing_alt` -> `thetaOne_of_ties`) and in printed step (f) is theta'theta f = lambda f with lambda > 0. | Statement: "of the linked inputs" -> "of the sum of representations". |
| res:P11.S5.R10b.L4 | `GlobalTheory.T.c_statement_of_pair_lift_splitBC_repOfLoc` | EXACT | Join, `RowsAAlt`, `RowsB`, `adm1` = (BC), `adm8` = `Rows.IsotInternal` = (A) for 1<=j<=m, `provisionFirst` = provision 41 and `CuspidalGaloisUnramified'` and `Conclusion42`, (PLi)/(SBC)/(RL) at every i; conclusion `RowsC D` (6 fields). No published input, none printed. | none |
| res:P11.S5.R10b.L5 | `GlobalTheory.T.type_nonzero_recursion_of_eigen'` (composite) | EXACT (composite) | Composite of the first root with `eigString_of_agree_aux41_adm7_tieLab` (discharging `EigString`: needs `AutomorphicFormsFiniteGL`, `provisionFortyOne`, `adm7_alt`, `tieLab`), `eigGood_of_archimedean_signature_adm5` (discharging `EigGood`: needs `provisionFortyOne`, `tieLab`, `MtParTie` = (Par), `adm1`, `tie0`, `ArchimedeanSignatureMatching`, `adm5`, `GoodIdempotentFixesLocalisationForms`, `GoodIdempotentReadsAsGoodTypeProjector X`) and `NRows.goodIdempotentFixes_of_onlySeriesOfLabelActs` (`SerLoc D` = (T4) at every i implies `GoodIdempotentFixesLocalisationForms D`). All these hypotheses are among the printed ones (rows A and B supply tieLab, tie0, adm7_alt, adm5, ASM; extra hypotheses only weaken). Conclusion = `TypeNZRec D.nd D.naut i` with `eigC` = sum of T(Pi) over pt(Pi)=x and `ZgoodN` = Z^good_i. | none |
| res:P11.S5.R10b.Scope | (remark; `NRows.ThetaLocalInputsAlt`, `NRows.LinkedInputs`, `NPin.CharacterChoiceJoin`, `NRows.RowsAAlt`/`RowsB`/`RowsC`, `RowCopy.TypeNZRec`) | WRONG | (1) (B3) description omitted the premise of the second clause of `At.MonodromyInertiaType` (root multiplicity of chi_1(gamma_{i,w}) in the inertia polynomial at the tame generator at most t) and the dimension r of `a`, so the described (B3), which is conclusion (b) of R10b, is not what Lean proves; it also used the undefined phrase "places of the first kind". (2) (B2) = `At.ThetaLocalSplit` was identified with (PLi); Lean's premise is `thetaOf` (Pi is the theta lift of sigma), not "paired"; (PLi) implies (B2) but is not it. (3) Join: same misdescription of `MtForm` as in L2. (4) Item (i): `CarUAlt`'s compatibility above l is asserted only at local components sigma with `NcW (rc (algNorm sigma))`; the description omitted that premise (and the polarising character quadChar^n). Rows A, row C, (B1), (B4), (d), item (ii) otherwise checked. | (B3) rewritten from the Lean clauses (places of Q_i, and of S_i above p*_i when chi_{i,1} has inertia image of order 15 there; the splitting a (dim r) + b (dim t) at places of S_i above g_0,g_1 under the multiplicity premise; cancellation). (B2) restated with its Lean premise and the one-line reason it follows from (PLi). Join form corrected. (i): NcW premise and the polarisation added. |
| res:P11.S5.R10b | `GlobalTheory.T.theta_conditions_of_inputs_of_jumpsCard` | EXACT | Hypotheses: the 15 fields of `ThetaLocalInputsAlt` (13 classical inputs, mapped to A.7.1, A.7.4, A.7.2, A.6.9, A.10.1(f)/A.12.4, A.4.1, A.4.8, A.10.4, A.4.2, plus `CuspUAlt`, `CarUAlt`), `HarishChandraFinite` (A.6.2), `CuspRapidDecay` (A.6.3), `hL : RecTExists` (discharged by the proved `recTExists` = P10.S1.R06; rc is `Classical.choose` of it, as the statement says), `LinkedInputs hL D`, `JumpsCard`. Conclusion `PointConditions' D` = rows A, B, C, `forall i, TypeNZRec`, and `forall L : SizeData2 D, TwistedPlaces.adm3 L` = (e) (`lifts` = Icc 1 m, `TwPl` = twisted, `dZ0` = dim Z_j(mu_0)). Its (b) refers to Scope (iii); with the uncorrected Scope, (b) asserted the overclaimed (B3) (see Scope row); with the corrected Scope it is exact. | none (text); see Scope |

## Details with Lean evidence

### res:P11.S5.R10b.L2 (DEVIATION, corrected)

`GlobalTheory.T.nonempty_join_of_agree : HarishChandraFinite -> CuspRapidDecay -> forall hL D (P : CharacterChoiceData hL D) (X : RealAt D P.cf P.C P.tp) (_ : Agree X P.M P.rep), Nonempty (CharacterChoiceJoin P)`.

`CharacterChoiceJoin P` (CharacterChoiceData.lean:54-58): `form : forall i, MtForm D P.M i`; `rowM : forall i, RowMod D P.rep (D.nd.j i)`; `th : forall i (j : Fin D.R.m), j.1 + 1 = D.nd.j i -> ThetaMod D P.M i (rowM i) (P.tp.tup (D.nd.mu i) j) P.cf.eta`.

`MtForm` (ThetaMod.lean:62-68):
```
def MtForm (D : D7) (M : MtFam D) (i : D.nd.Loc) : Prop :=
  ∃ B : (GAf D.host.E D.R.nV → (M.loc i).wt.W) →ₗ⋆[ℂ] (GAf D.host.E D.R.nV → (M.loc i).wt.W) →ₗ[ℂ] ℂ,
    (∀ f ∈ NG.AFall .. (M.loc i).wt.ρ, ∀ f' ∈ NG.AFall .., B f f' = conj (B f' f) ∧ (f ≠ 0 → 0 < (B f f).re) ∧
        ∀ h, B (NG.rt .. h f) (NG.rt .. h f') = B f f') ∧
    ∀ x y, inner ℂ x y = B ((M.loc i).real x) ((M.loc i).real y)
```
So the form lives on the algebraic modular forms of weight `(M.loc i).wt`, is invariant under right translation, positive and Hermitian there, and induces the inner product of M^t through `(M.loc i).real`. "An invariant form on M^t_{mu_i,j_i}" does not describe this (no group acts on M^t). `D.nd.j_range : 1 <= j i <= m` makes the lift index j = j_i - 1 exist, so the rest of the description is right.

### res:P11.S5.R10b.L3 (DEVIATION, corrected)

`b_conditions_pairLift_splitBC_repOfLoc_of_a : ThetaLocalInputsAlt -> forall hL D P, CharacterChoiceJoin P -> RowsAAlt D -> SumRepresentations.adm1 D -> (forall i, LamPos D (mu i) (j i)) -> RowsB D ∧ forall i, PairLift ∧ SplitBC ∧ RepOfLoc`.

`SumRepresentations.adm1 D := At.admBC D.nd D.naut`, `At.admBC := forall i (P : A.AV i), ∃ Pa, IsBCV N A i P Pa` = (BC). The linked inputs are `LinkedData` (P, X, agree, e0read) and `LinkedDataNamed` (hypO, c1, bc : SphericalInertData.Conclusion1, lam, isot, ser, typeNZ): no admissibility condition. The parenthesis now says "of the sum of representations", matching `SumRepresentations.adm1` and Step 4 of R10b.

Not changed (correctly proved stronger form): `LamPos D mu j := forall sigma, (forall f in isot j sigma, thetaP mu j (thetaT mu j f) = lamP mu j sigma • f) ∧ (isot j sigma ≠ ⊥ -> 0 < lamP mu j sigma)`, where `lamP` is the field `Rows.Data.lamP` (the reals lambda'_{mu,j,pi} of (R10) of P3.S4.R01b) and `thetaT = adjoint thetaP`. The printed hypothesis only asks that some such reals exist. In `latticesB_closing_alt` the hypothesis `hpos` is used only in `thetaOne_of_ties`, and printed step (f) uses only theta'theta f = lambda f ≠ 0; so the existence form is proved by the same argument. (PLi), (SBC), (RL), (BC), pairing checked against `RowTie.PairLift`, `RowTie.SplitBC`, `RowTie.RepOfLoc`, `ThetaExh.Pairs`, `ThetaExh.liftPar` (= (loc_W ⊞ Speh(mu-part)) ⊗ eta_T^{-1}).

### res:P11.S5.R10b.Scope (WRONG, corrected)

(B3). `SumRepresentations.ArchimedeanSignatureMatching D := At.MonodromyInertiaType D.nd D.naut` (SumRepresentations.lean:311-321):
```
(∀ i P w, (w ∈ N.S i ∨ w ∈ N.Q i) →
    (w ∈ N.Q i ∨ (Del N i ∧ (w ∈ placesOver H.E H.pde ∨ (N.l i = H.pde ∧ w ∈ placesOver H.E H.pde')))) →
    A.mono0 (A.locV i P w) ∧ ∀ σ ∈ Ine .., A.inePol (A.locV i P w) σ = (X - 1) ^ R.r * (X - C (iotaO N A i (chi1 N i σ))) ^ R.t) ∧
(∀ i P w, w ∈ N.S i → (∃ k, w ∈ placesOver H.E (H.g k)) → TameGen N (N.plOm.1 w) (N.gam0 i w) →
    (A.inePol (A.locV i P w) (N.gam0 i w)).rootMultiplicity (iotaO N A i (chi1 N i (N.gam0 i w))) ≤ R.t →
    ∃ a b, A.locV i P w = A.lpSum a b ∧ A.lpDim a = R.r ∧ A.lpDim b = R.t ∧ A.mono0 b ∧
      ∀ σ ∈ Ine .., A.inePol b σ = (X - C (iotaO N A i (chi1 N i σ))) ^ R.t) ∧
∀ w (a b c : A.LP w), A.lpSum a c = A.lpSum b c → a = b
```
with `Del N i := forall w ∈ S i, w above (if l i = pde then pde' else pde) -> Nat.card ((Ine w).map (chi i 1)) = 15`. Since `S_def` excludes places above l_i, the first clause applies exactly at the places of Q_i and, under `Del`, at the places of S_i above p*_i. The `TameGen` premise holds automatically (field `restN_tameGenerator_generates` of the local Hecke datum; P11.S1.R01 "tame generators"), but the multiplicity premise does not; the old description asserted the splitting unconditionally, which Lean does not prove. Through R10b (b) this was an overclaim of R10b.

(B2). `SumRepresentations.adm3 D := At.ThetaLocalSplit`:
```
∀ i σ P, thetaOf N A i σ P → ∀ w, IsSplitPl H w →
  A.locV i P w = A.lpChar (A.lpSum (A.locW i σ w) (spehLoc N A (muPart N A i) w)) (A.locG A.etaTinv w)
```
with `thetaOf i σ P := (isot (j i) σ).map (thetaT (mu i) (j i)) ≠ ⊥ ∧ (isot (j i) σ).map (thetaT ..) ≤ A.typeV i P`. The premise is "P is the theta lift of σ", not `Pairs`; (PLi) (`RowTie.PairLift`, premise `ThetaExh.Pairs`) implies it (take F = theta f), so L3's proof sentence "(B2) is (PLi) at every i" is now covered by the reason given in the corrected description.

Join: see L2.

Item (i). `UpperTheory.GalS.CarUAlt` (WeightsConj.lean:55-66): after `IsGalUAlt π (quadChar E ^ a) ι r wt HT`, the above-l clause is
`∀ P AI, Nonempty (LocTied l P AI) → ∀ w ∈ placesOver E l, ∀ A h O Bw hj σ, π.IsLocComp w σ → ∀ rc, IsRecT h rc → NcW (rc (algNorm σ)) → Ab (wdAt P ι Bw h hj (r.comp ..)) (rc (algNorm σ))`,
with `NcW y := TmW y ∧ y.mono0 ∧ SqW y`. The NcW premise and the polarising character `quadChar E ^ a` (quadChar = idele norm sign character of E^+, i.e. the character of E/E^+) are now stated. The description of `CuspUAlt`/`IsGalUAlt` (cont, ss, away, weights, weights_conj, above) was checked and left as it was.

Checked and unchanged in the Scope: row A names against `RowsAAlt` (tieLab, `RowCopy.HeckeSplitOne` with its parenthesis, tie0 = TieLP ∧ TieAut ∧ TieGal, `adm2_alt` = `AutomorphicGaloisAdmissible`, an1, an2, adm5, `adm7_alt` = `AllCuspidalOpenBound` (all a ≥ 1, csd, ralg, every w), `CuspidalGaloisUnramified'` = `UnusedSlot55` := True, gsp); (B1) = `RowCopy.RowSize`; (B4) = `RowCopy.ThetaOne` with `N.thetaOf`; row C field names against `RowsC`; (d) = `RowCopy.TypeNZRec` with `N.eigC`, `N.ZgoodN`; item (ii) against `LinkedInputs`, `LinkedData`, `LinkedDataNamed` (seven fields), `JumpsCard`. The list given for `CharacterChoiceData` is a one-level summary and omits some fields (`Q_eq`, `lab`, `cg`, `row`, `ty`, ...); not changed (the remark says it is not a full definition).

### res:P11.S5.R10b (EXACT; notes)

- `RegularAlgebraicPurity` is listed in the Lean line of A.10.1 (item (f), a pointer to A.12.4) and of A.12.4: the citation of A.10.1 is acceptable.
- `UnlinkedProductIrreducible` requires the cuspidal supports to differ by no unramified twist, which is implied by A.7.1 "disjoint supports" (twists by |det|^e, e in {-1,0,1}): fine.
- `HeckeLAdicParameterAboveAlt` (the l-adic parameter above l of an algebraic Hecke character equals rc of the character for every admissible rc) was checked against A.4.8(c) down to the law `LawsT.one` (rc on characters is composition with a local Artin map `a`) and `LocLanglands.IsLocalArtin` (surjective, continuous on inertia, ord(a(σ)) = -deg σ, factors smooth characters, compatible with global Artin), which are exactly the conditions on alpha_w in A.4.8(c). NOT CHECKED below that level: the identification of `cls (Irr.ofDet 1 ξ hξ)` with the class `.ofChar ξ` and of `wdAt P ι Bw h hj` with the Weil-Deligne representation of A.4.8(b)-(c).
- (e): `TwistedPlaces.adm3 L := ∀ j ∈ lifts D, ∀ w, TwPl D w → L.zeroSpaceRankAtPlace j w = L.dZ0 j`, `lifts D = Icc 1 m`, `zeroSpaceRankAtPlace = finrank (Zj (muTw w) j)`, `dZ0 = finrank (Zj mu0 j)` = \dZ j (P11.S1, "theta rank"). Exact.
- The proof of R10b (Step 3) describes (B') with "a real lambda_pi(mu,j)"; Lean `LamUsed` concerns the reals `lamP` = lambda'_{mu,j,pi} of the rows datum. Step 4 then needs only the existence form of L3 (see L3), so the proof stays valid; no ledger added.

### L1, L4, L5

L1: `RowsAAlt` fields as in the Scope paragraph; `JumpsCard` (DataN.lean:1353) quantifies over all local indices i (`D.nd.Loc`), and every local index is twisted (`NData.w_tw`), so "at the twisted local indices" is right.
L4: as in the table.
L5: `DownLift.TypeNZ R i t := ∀ h, IsOpsV R i t h → ∀ s, HasString R i t s → ∀ y, IsEigV R i t h s y → GoodVt R i t y → R.thG i t y = 0 → y = 0` for i : Fin m, matching "statement (ii) of P6.S4.R05 for R_X, every lift index and index t'"; `TypeLeaf.SerLoc` = (T4) of P11.S5.R07.D1; `N.MtParTie` = (Par).

General remark (L1-L5): "Let rc be a choice of admissible local maps" quantifies over all choices, while Lean works with `Classical.choose` of `RecTExists` (`CuspRep.ParLawsT.locRecT`). The proofs use only `IsRecT` of the choice, so this is a stronger form proved by the same argument; R10b itself states the choice correctly. Not changed.
