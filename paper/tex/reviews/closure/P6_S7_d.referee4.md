# Referee 4 report: P6_S7_d (independent referee, 2026-12-09)

Scope: the seven lemmas added in the third closing pass (res:P6.S7.R21.L11 to res:P6.S7.R21.L17, statement and proof), the recall paragraphs that precede them ("The local unfolding model", "Flat tensors and unfolding terms", the product-function paragraph before L16), and the proof of res:P6.S7.R21.L5 (statement unchanged since 2 Dec; the proof now cites L16 and L17 instead of res:P6.S7.R21.Ledger). Every declaration named below was read with `rhq.py sig/src/file` and `rhx.py deps`; the structures and predicates used by the statements were unfolded first (scratch notes: `paper/tex/build/scratch_ref4_P6_S7_d/blind_lean_notes.md`). Lean quoted below is pasted from the tool output.

Result: no blocker, no outline, one major (a statement of L11 that, through the definition of an e-place model in P6.S3.R01 (10), did not say what the Lean says), four minor points; all repaired in place. No Ledger remark is needed; none was restored. Build `P6_S7_d_ref4`: OK, 43 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; the 140 undefined references all point to labels of other files (every `\cref` target is in the file or in `label_index.tsv`); ASCII only; CRLF kept (1335 lines); all 116 Lean names of lines 746 to 1110 exist in the declaration index.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S7.R21.L11 | `GlobalTheory.SplitLinear.om_model_of_base` | DEVIATION | The hypothesis "T_m an e-place model of f_0 for Lambda_W with constant 1" refers to the definition of P6.S3.R01 (10), whose modulation law is `T(psi_A(<.,Z_0>)h)=rho(Z_0)Th` with the pairing `<Z_1,Z_2>=1/2 tr(xi_0 h(Z_1,Z_2))` of P6.S3.R01 (8) (= `symplOH`). The Lean hypothesis is `IsPlaceModel ψ (symplO S T) (heisO ψ S T) a ... 1 f₀ Tm`, whose modulation law uses the full form `symplO = tr(xi_0 h)` = 2<.,.>. With the half form the two laws are incompatible (for x in Lambda_e, y in the conjugate half, they force psi(B(x,y))=psi(B(x,y)/2)), so the printed hypothesis is unsatisfiable when f_0 is non-zero and the printed lemma was vacuous rather than the Lean statement. (Also: P6.S3.R01 (10) asks the model to take values in theta functions and the laws on all functions; the Lean asks neither, only the laws on functions Schwartz--Bruhat on the e-half.) Everything else (Weil datum with standard psi, self-dual lattices, `latO` with `fun _ => True`, `a*a=a`, `infPart a = 0`, theta f_0, the hypothesis on om(g,h)f_0 with `halfInd`, `actO g⁻¹ h⁻¹ x = h⁻¹xg`, conclusion for `IsSBHalf` Phi) matched. | The statement now defines the notion it uses: a linear map with `T_m(1_{Lambda_W cap eW})=f_0`, `T_m(Phi(.+x))=H(x)T_mPhi` (x in eW) and `T_m(psi(B(.,y))Phi)=H(y)T_mPhi` (y in conj(e)W) for Phi Schwartz--Bruhat on the e-half, with `B=2<.,.>=tr(xi_0 h)` the full form; label, origin mark and `\Lean` line kept. |
| res:P6.S7.R21.L12 | `GlobalTheory.T.weilLatticeVacuum_eq_prod_splitPlace_factors` | EXACT | All hypotheses match (`IsWeilDatumO`, `IsSelfDualC` twice, `IsIdemAt (idemAt w) w`, `InjOn` of restriction, `CharUnramAt` off P, `GfC`, `latHat` preserved, `IsThetaFunO`, `IsLatVac` unfolded field by field); factor `splitFacO χS χT x y = (χT x)⁻¹ * χS y` at `detIdl e V g = e*det+(1-e)`. Same statement as res:P6.S7.R15.L3 of P6_S7_b. | none |
| res:P6.S7.R21.L13 | `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor` | EXACT | (a): `IsUnif`, `HasConductor ψ 1` (conductor O_k), `1 ≤ e`, `CondLE` (trivial on `unitCong (ϖ^e)`), `PassesThrough`, all levels open and `≤ KO`, `PiLocalization₂.IsAdmissible` (path, `IsLevel` on inner vertices, `IsTensor`, `IsAdmissible`); (b): `TopLevelInv.isAdmissible_flips` and `FirstRowEndLaw.flips_law` (`g Y ∈ KO` for all Y, `g x = 1` for x in l, `CanFlip`). Recall paragraph checked against `Grid`, `edgeFactor`, `moveArgs`, `pathAct`, `flipPath`, `flipLevel`, `flipTensor`. | none |
| res:P6.S7.R21.L14 | `GlobalTheory.T.flatTensor_moveArguments_lastRow_vertex` | EXACT | (a) as in the Lean (`j+1<m`, `valuation (gdet κ) = 1`, `v ∈ symN k (Fin n_{j+1}) (m-1-(j+1))`, `toFrame g = v * embX κ`, `colMove`); (b) `TopZeroFirst.flatTensor_moveEnd` (`2 ≤ m`). The recall of `topRank`, `StepVar` (`Free (c/2+1)` or `Kept`), `stepPt`, `colVar`, `rowVar`, `phase`, `downMap`, `fill`, `toFrame`, `symN`, `symPr`, `flatTensor` (Bochner integral) was compared definition by definition; the ordL description of `symN` is correct (join of the two unipotent groups). | none |
| res:P6.S7.R21.L15 | `GlobalTheory.TopLevelInv.datum_colMove` | EXACT | (a) `datum_colMove`; (b) `TopZeroFirst.datum_end` (`IsUnram η`, `toFrame(ρ.base u ρ.base⁻¹) = embX κ`); (c) `FlatRowMove.flat_move` (stated there for any g with `g (j+1,m) = 1`; the printed form is the case `g = ρ(β)`); (d) `LastVertexLoc.datum_moved` with `ColMoved`, `RowMoved` unfolded; (e) `FirstRowTermLaw.datum_law`. | none |
| res:P6.S7.R21.L16 | `GlobalTheory.T.expansion_product_invariant_inner_vertex_level` | EXACT | The four roots (with `unfoldingExpansion_productFunction_fixed_by_Kplus`, `expansionTensorSum_invariant_gridRowLevel`, `productFunction_totalTensor_invariant_lastArrows`) have the printed hypotheses; `movedCol`, `moveFirst`, `moveV`, `colShift`/`rowShift` and `toPair` unfold to the families f^{X,k} of the notation paragraph (side of each pair checked: `toPair (.chi _ _) g h = (negGA _ h, g)`). | none |
| res:P6.S7.R21.L17 | `GlobalTheory.T.twist_first_coefficient_law` | EXACT | `ThetaLocalInputs → SumOKK → Big ...`; `SumOKK = Big fun ch => ∀ t a, ch.S.SumOK t (ch.Phi a)` is discharged by P6.S6.R10c (a), so the printed statement (published inputs only) is the Lean statement; `rowShift0` is the action at (1, st⁻¹ k st) on V_{0,m}; `levEnv ... .J`, `.χ` are J_t, chi_t. | none |

Verbatim Lean for the deviation (L11):

```
[theorem] GlobalTheory.SplitLinear.om_model_of_base  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/OmEqSumLattice.lean:84-140, dom=3)
    84| theorem om_model_of_base : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (S T : HSp D) (χS χT : (AE D)ˣ →* Circle) (om : GA D S × GA D T →* Module.End ℂ (WO S T → ℂ)) (ΛS : Submodule (𝓞 D.host.E) (Fin S.rank → D.host.E)) (ΛT : Submodule (𝓞 D.host.E) (Fin T.rank → D.host.E)) (a : AE D) (f₀ : WO S T → ℂ) (Tm : (WO S T → ℂ) →ₗ[ℂ] (WO S T → ℂ)), IsWeilDatumO ψ S T χS χT om → IsSelfDualC S ΛS → IsSelfDualC T ΛT → a * a = a → infPart D a = 0 → IsThetaFunO ψ S T f₀ → IsPlaceModel ψ (symplO S T) (heisO ψ S T) a (latO S T (ΛS : Set (Fin S.rank → D.host.E)) (ΛT : Set (Fin T.rank → D.host.E)) fun _ => True) 1 f₀ Tm → ...
```
```
    28| def symplO (S T : HSp D) (x y : WO S T) : AF D.host.F :=
    29|   Algebra.trace (AF D.host.F) (AE D) (incA D D.host.xi0 * hO S T x y)
    30| 
    31| def symplOH (S T : HSp D) (x y : WO S T) : AF D.host.F :=
    32|   algebraMap D.host.F (AF D.host.F) (1 / 2) * symplO S T x y
    33| 
    34| def heisO (ψ : AddChar (AF D.host.F) ℂ) (S T : HSp D) (w₀ : WO S T) (f : WO S T → ℂ) : WO S T → ℂ :=
    35|   fun w => ψ (symplOH S T w w₀) * f (w + w₀)
```
```
   250| structure IsPlaceModel (ψ : AddChar (AF D.host.F) ℂ) (B : Mx D m n → Mx D m n → AF D.host.F)
   251|     (hs : Mx D m n → (Mx D m n → ℂ) → (Mx D m n → ℂ)) (e : AE D) (Λ : AddSubgroup (Mx D m n)) (c : ℂ)
   252|     (f₀ : Mx D m n → ℂ) (T : (Mx D m n → ℂ) →ₗ[ℂ] (Mx D m n → ℂ)) : Prop where
   253|   trans : ∀ Φ, IsSBHalf e Λ Φ → ∀ x, IsHalf e x → T (fun t => Φ (t + x)) = hs x (T Φ)
   254|   modul : ∀ Φ, IsSBHalf e Λ Φ → ∀ y, IsHalf (cA D e) y → T (fun t => ψ (B t y) * Φ t) = hs y (T Φ)
   255|   vac : T (c • halfInd e Λ) = f₀
```
Paper, P6_S3.tex line 44: `\langle Z_1,Z_2\rangle=\frac12\mathrm{tr}_{\A_E/\A}(\xi_0\mathrm h(Z_1,Z_2))`; line 46: an e-place model satisfies `\mathsf T(\psi_\A(\langle\cdot,Z_0\rangle)\mathsf h)=\rho(Z_0)\mathsf T\mathsf h` if `\bar{\mathsf e}Z_0=Z_0`.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S7.R21.L11 | SOUND | (statement: major, see above) | Proof matches `om_model_of_base`: self-duality and finiteness of Lambda_W/k Lambda_W (`latO_selfDual_approx_sign`, `latO_finite_mod`), Phi in the span of the waves by finite Fourier inversion (`mem_waveSpan`), `placeModel_wave`, `wave_act`, two uses of `om_heis`; the wave and the displayed chain were recomputed (they use the full form B, as the Lean does, which only the repaired statement makes consistent with the hypothesis). | statement repaired (see above); proof unchanged |
| res:P6.S7.R21.L12 | SOUND (minor repaired) | minor | Matches `weilLatticeVacuum_placeSet_induction`, `om_fixed`, `LevelClosure.mem_of_isClosed`, `om_locPart_pair`, `om_split_halves` (`om_eq_smul_sum` with R={0}, `exists_invariant_form'`, then r=1 from `om_unit`). The averaging argument was off by one: with `H(Ny)φ=φ` the sum `Σ_{k=0}^{N} H(ky)` sends `H(y)φ-φ` to `H((N+1)y)φ-φ`, not 0; the commutation of the operators was not justified. Lean: theta functions have a level (`IsThetaFunO`, field `level`, lines 44-45 of LocalNewformFunction.lean, quoted below the table). | N now chosen with `H((N+1)y)φ=φ` (exists by the level axiom, y having zero archimedean part), telescoping identity written, commutation justified by isotropy of the conjugate half. |
| res:P6.S7.R21.L13 | SOUND | none | Step 1 recomputed: the three changes of variable (T to T M_1^{-1}, h_1 = h diag((M_1^T)^{-1},M_2), S to S M_2^T) give eq. (sqcol) = `SquareFlipCols.squareFlip_blockDiag_cols`; h_1 = diag(u^{-1},1)h and S to u^T S give (sqrow) = `SquareFlipRows.squareFlip_one_rows`. Step 2: edge-factor identity = `FlipAdm.edgeFactor_square`, the column actions on the two routes recomputed from `moveArgs .one`. Step 3: inner vertices of the flipped path, (i+1,j+1) not on a monotone path through (i,j+1),(i,j),(i+1,j). (a) of L13 is also res:P6.S7.R15.L4. | none |
| res:P6.S7.R21.L14 | SOUND | none | Step 1 = `periodStep_inv_mul_point_shape`, `fourierJacobiStep_leftChange_measurePreserving`, `stepPoint_mul_periodUnipotent_GL_measurePreserving`. Step 2 recomputed entry by entry against `lastRowVertex_adjacentSteps_translate_frames`: the expansions of ch(d_0), ch(d_1) (cross terms only for 2l+1=c), the three relations from VW=1 at (in2(l),in2(l+1)), (in2(l_0),in1(α)), (in1(α),in2(l_0+1)), cancellation of all changes; for c even the kept entries rowVar(j), colVar(j+1) are unchanged. Step 3 (j+2=m and (b)) checked against `FlatStep.flatTensor_moveArgs_mulSingle` (second branch) and `TopZeroFirst.flatTensor_moveEnd`. | none |
| res:P6.S7.R21.L15 | SOUND (minor repaired) | minor | (a)-(e) match `datum_colMove`, `datum_end`, `flat_move`, `datum_moved`, `datum_law`; edge factors recomputed from `edgeFactor`/`kappa`; fills recomputed from `fill` (y_m=0 needed in (d) for the edge ex_{m,m}). In (a) the sentence "since |det g|=1, the two η-factors cancel" gave the wrong reason: the η-factors cancel because both are evaluated at (m,j+1); |det g|=1 kills the absolute-value factors. | wording corrected |
| res:P6.S7.R21.L16 | SOUND (minor repaired) | minor | Matches `ExpansionInvariance.product_invariant`, `TopLevelInv.local_invariant` (c_1, c_2 from `omega_conj_vac_low`: truncated conjugate fixes the vacuum, `SplitLinear.law_orth` on loc(t), modulus factor 1), `vec_eq_model`, `IsExpansion` (`d.z = 1`, product formula on e-half points), `unfoldingColumnArgs_movedPoint_conj_atPlace`, `datum_colMove`; (b) `TopZeroFirst.product_invariant`; (c) `vacuum_scalars_eq_product_edge_factors_row`, `rowAt_move`, `flat_move`; (d) `col_scalar`, `row_scalar`, `datum_moved`. Two inaccuracies: (i) the preamble asserted the conductor bound and the J_{t,w}-admissibility of T_flip without noting that the flips leave the level family unchanged, and without the source of the bound (`Good.locGrid_isGood`; already res:P6.S7.R15.L5); (ii) in (b) "no flipped square has corner (m,0)" is false (the square (m-1,0) has (m,0) as a corner); what L13 (b) needs is `g x = 1` at the squares x of the flip order: `(∀ x ∈ l, g x = 1)` in `flips_law`. Lean: `| (_ + 1, _ + 1) => KO (Kw w) _` in `givenLevel`. | preamble now cites res:P6.S7.R15.L5 and `locGrid_isGood` (conductor bound, η_w unramified) and says why the level family is J_{t,w}; (b) now says (m,0) is not a square (i,j), i,j<m, of the flip order. |
| res:P6.S7.R21.L17 | SOUND (minor repaired) | minor | Matches `first_coefficient_datum_law` -> `leading_coefficient_term_law_theta` -> `lift_splits_locally` -> `endomorphism_law_from_first_row_twist` (`Tflip_law` with `given_law_at` and `flips_law`; `scalar_of_is` = `vac_scalar` + `chi_mul_endLam`; `endLamAt_eq` gives the local factors) -> `law_gen` (`datum_law`). Same false "corner" sentence as in L16 (b) (the square (0,m-1) has (0,m) as a corner). | corrected as in L16 |
| res:P6.S7.R21.L5 | SOUND | none | Diffed against build/before_pass3: only the notation moved to the paragraph before L16 and the two Ledger items replaced by L16, L17. Hypotheses of L5 (a)-(d) are those of L16 (index shift j to j+1 checked); (e) uses L17 with u in K^row_0(t) cap J_t from (e1) (`FirstRowLevel.levRow_zero_le`), linearity in w', and L9/L10. Lean roots `normalisedKernelExpansionSum_levelInvariant`, `ExpansionInvariance.levels_invariant`, `FirstRowLaw.first_row_invariant_under_twist`. | none |

Verbatim Lean for the L12 repair:

```
    44|   level : ∃ U : AddSubgroup (WO S T), IsOpen (U : Set (WO S T)) ∧
    45|     ∀ u ∈ U, u.map (infPart D) = 0 → heisO ψ S T u f = f
```

Verbatim Lean for the L16/L17 repairs:

```
    32| theorem flips_law {ψ : AddChar k Circle} {ϖ : kˣ} {e : ℕ} (hϖ : IsUnif ϖ) (hψ : HasConductor ψ 1) (he : 1 ≤ e)
    33|     (g : Γ.VertexGroup) (hK : ∀ Y, g Y ∈ KO k _) (c : ℂ) :
    34|     ∀ (l : List (ℕ × ℕ)) (St : Γ.PiLocalization₂), (∀ x ∈ l, CondLE ϖ e (Γ.nu x.1 x.2)) → (∀ x ∈ l, g x = 1) →
```
```
   310| def givenLevel : (locGrid G t w).Level
   311|   | (_, 0) => glLatCong (unifAt w ^ cosExp G w) (stdLat (Kw w) _)
   312|   | (0, j + 1) => (stepGroup L t w (j + 1)).map (reGL (ixFin G t w (j + 1))).toMonoidHom
   313|   | (_ + 1, _ + 1) => KO (Kw w) _
```
```
   354|     (∀ w ∈ locPl G t, (locGrid G t w).IsGood (unifAt w) (psiAt W w) (depthAt G w)) ∧
   355|       Set.InjOn (fun w : Pl D.host.E => w.under (𝓞 D.host.F)) (locPl G t) :=
```

Outline test: no step of L11-L17 or of L5 is an unsupported assertion. Steps resting on pointers whose declarations contain real arguments are cited to the place where the argument is on the page: the split-place linear model law (`SplitLinear.law_orth`, via `law_sum`, `law_place`, `law_enlarge`) to P6.S3.R01 (8) and Step 2 of the proof of P6.S3.R04.L2; the admissibility of the given stage and the eigenvalue law of the step functions at (0,m) (`GivenAdm.givenStage_isAdmissible`, `FirstRowEndLaw.given_law_at`) to the proof of res:P6.S7.R15.L5 (row and column laws); the conductor bounds to `Good.locGrid_isGood` (also in the proof of res:P6.S7.R15.L5). These are minor citation-level remarks, not gaps.

## LEDGER REMARKS

No remark titled "Ledger" is in the file, before or after this review. The former res:P6.S7.R21.Ledger (items (B): the product identities (PI_X) of L5 (a)-(d), about 460 declarations under `GlobalTheory.T.expansion_product_invariant_inner_vertex_level` (315), `unfoldingExpansion_productFunction_fixed_by_Kplus` (22), `expansionTensorSum_invariant_gridRowLevel` (55), `productFunction_totalTensor_invariant_lastArrows` (72); and (C): the product identity (PI_0) of L5 (e), `GlobalTheory.T.twist_first_coefficient_law` (68)) was removed by the third pass. Both items are now proved on the page (L11-L17, checked above); nothing was restored. Inherited items resolved: 2.

## CHANGED BY THE REFEREE

res:P6.S7.R21.L11

## REQUESTS TO OTHER FILES

- P6_S3 (res:P6.S3.R01 (10), definition of an e-place model): the modulation law is printed as `T(psi_A(<.,Z_0>)h)=rho(Z_0)Th` with the half pairing `<.,.>` of (8). The formalization (`IsPlaceModel ψ (symplO S T) (heisO ψ S T) ...`) uses the full form `symplO = tr(xi_0 h) = 2<.,.>`; with the half form the translation and modulation laws are incompatible (no non-zero model exists). Please print the modulation law with `psi_A(2<.,Z_0>)` (equivalently `psi_A(tr(xi_0 h(.,Z_0)))`), and record that the formalization requires the two laws only on functions Schwartz--Bruhat on the e-half (as P6.S6.R08.D1 (W6)/(f) already says) and does not require values in theta functions. All later uses (P6_S6_a (W6), (f) "has a vector", P6_S7_b, this file) inherit the definition.
- Appendix D (P16_S15.tex, generated by appendix_BD.py on 2 Dec): its table still lists `\cref{res:P6.S7.R21.Ledger}` (P6_S7_d, 4,978), a label that no longer exists; regenerate.
- P6_S7_b: res:P6.S7.R21.L12 restates res:P6.S7.R15.L3 and res:P6.S7.R21.L13 (a) restates res:P6.S7.R15.L4 (with their proofs); no action required, a later editor may replace the duplicates by citations.
