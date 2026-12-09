# Review of P6_S7_d (units P6.S7.R21 with lemmas L1-L5, P6.S7.R22)

Referee pass against the Lean. Files: `paper/tex/sections/P6_S7_d.tex`, `paper/tex/sections/P6_S7_d.evidence.md`.
Build of the draft (`--name P6_S7_d_ref`): OK, 14 pages, 0 undefined control sequences, 0 multiply defined labels,
45 undefined references (other chunks).

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed (draft) |
|---|---|---|---|
| P6.S7.R21.L1 | `GlobalTheory.DefiniteClassReal.integral_eq_finClSum_avg` | DEVIATION (notation only) | Content exact: Lean weight `μ(K''.comap finE).toReal / gamOrd` is printed as `1/([K:J]·|Γ_J|)`, the identity `μ(J×G_∞)=[K:J]^{-1}` is proved in the text; extra conclusions (continuity, boundedness, integrability) are proved. Second display = Lean root with `K''=K`; regrouping clause = `ClassRegroup.finCl_regroup` (Lean also gives `μ(J)≠0`). Fault (d): in the regrouping clause the letter `f` is both the function and the subscript "finite" (`f(γ_f g u)`, `f: G_{V,f}→C`); `f` is also a fixed letter (C.1). |
| P6.S7.R21.L2 | `GlobalTheory.JetsOne.glue` | DEVIATION (special case) | (r), lifts, `𝒫`, conclusion, class sets, representatives: exact (`pairP`, `ptV`, `ptX`, `liftC`, `r1`-`r3` unfolded). Printed hypotheses are stronger than Lean: `W_l` finite-dimensional (Lean `Mo n` any complex module); continuity of `k↦λ_l(ϱ_l(k)^{-1}w)` demanded for `l≤N` on both chains (Lean `ArrowOK n` only for `n<N`); (d) demands continuity of the first factor alone (Lean `LastOK.coef`: continuity of the product); `N≥1` (Lean any `N`). `IsDefiniteSpace` (signature field) is intrinsic in the paper's hermitian spaces (P4.S4.R00a), so its omission is correct. Added conclusion "every integral converges absolutely" is proved. |
| P6.S7.R21.L3 | `last_functional_compatible` (private, PairingOfPointsExpansion.lean) | EXACT | `∃ c, ∃ s = stabilizerEmbedding, LastOK(…) s finEmb (c•brPair)` for all `Λ, Λ'`; stated in the fixed context (Lean: any grid choice whose level datum is based at `μ0`; the narrower context suffices for the only use). Definiteness and triviality-on-finite-points fields of `LastOK` are carried by (a) and L4. |
| P6.S7.R21.L4 | `GlobalTheory.JetsOne.col_real` (+ `form_real`, `col_left`, `col_fix`, `psiC_right`, `form_aut`, `col_chain`, `row_chain`, `col_near`, `row_near`, `defPer_eq`, `isMeasDef_of_isTermVol`, `exists_isTermVol`) | DEVIATION | (i) = `col_real`/`form_real` exact (`fr` = `rhoVr(fr)^{-1}`, `fr'` preceded by `funOf`). (ii) = `col_left`, `col_fix`, `form_aut`, `psiC_right` exact. (iii) = `col_chain`/`row_chain` + `col_near`/`row_near` exact for `n<m`; the draft's reference to (a) of L2 "for l≤N" is not in `col_chain` (n<m). (iv) = `posDef_top`/`posDef_grid`, `isCO_levTop`/`isCO_levRow`, `exists_isTermVol` exact. Deviations: superfluous hypothesis "published inputs" (no root uses `ThetaLocalInputs`); the kernels named in (iii) are those "of the Fock vector `fock(d_{1,j},P_col,j)`" of the recall paragraph, whereas Lean `colKer S P d = W.ker (W.fock (movedVec t S d) (P.1 j))` (moved vector, as in P6.S6.R08(c)). |
| P6.S7.R21.L5 | `GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant` (= `ExpansionInvariance.levels_invariant`); (e): `GlobalTheory.FirstRowLaw.first_row_invariant_under_twist` | DEVIATION | (a)-(d) exact in content (`levTop 0 = K^+` by `rfl`; `Ψ(update … 0)=Ψ(x0)` for `j>0`). The Lean hypotheses `L.Is μ0`, `Coprime pde (QS·q) ∧ Coprime pde' (QS·q)`, `∀ P ∈ L.Q t, absNorm ccK ∉ P` are replaced by the undefined phrase "a grid choice with its Hida setting". (e) exact (Lean hypotheses `ThetaLocalInputs`, `SumOKK`; `SumOKK` follows from `ThetaLocalInputs` by `T.sumOKK_of_theta_local_inputs`, so "assuming the published inputs" is exact). |
| P6.S7.R21 | `GlobalTheory.T.twisted_pairing_identity` | EXACT | `ThetaLocalInputs → SumOKK → Big (∀P ∃κ ∀ t a, ∀β∈supp, ∀ M τ, IsTermVol → IsExpansion → ∀ y, defTot(M, single P 1, τ; colFn a, formTop t y) = κ·classSum(Φ a, β, τ; psiC(Ψ a), formC t y))`; dropping `SumOKK` is legitimate (`sumOKK_of_theta_local_inputs`). "Consequently" part = `StepJets` (`twisted_jets_assemble`, `jetsAt_of_one`; `∀ t Φ β ∃ M` for every datum and coset family) exact. Terminology only: "grid choice ch" for the choice, "polynomial Fock vectors" for the polynomials `Q` of R08(c), "theta space" for `H_X(t)`. |
| P6.S7.R22 | `GlobalTheory.RowClaim.Join.thetaLift_row_properties_conj` | DEVIATION | Hypotheses: `ThetaLocalInputs`, `WeilTensorModels.ThetaIntegralsAgree` (contains `OneConst`, `StepBeta`, `StepAlpha`: Theorem K, P4.S7.R18/R19), `WeilTensorModels.LocalMatching` (P4.S6.R07), `SquareSt.{WeilConvergence, LocalMatching, ThetaIntegralsAgree}`: unfolded through `IsTriple`, `IsMatch`, `IsCoinvMap`, `IsIrred`, `HasInfExp`, `ResEta`, `IsHeckeChar`, `ModInt`, `IsHaarFD`, `finRel`, `algF`, `IsFinF`, `fockF`, `thetaInt`. (a) `SumOKK`, (d) `Formula2K`/`FormulaAt` (root of unity = `∃n>0, ζ^n=1`; `c : Fin m → Fin m → T → ℂ`), (e) `SumRatK` (all rational `x`): exact. (b) `ConstK = SquareNonzero ∧ c≠0`: draft omits the integrability conjunct `SquareConv` (big kernel and translate integrable) and does not name the translate datum `z` and points `g', g''`. (c) `LinK = ConvK`: printed as "ψ_K(a,u) converges". (S1)-(S3): letter `p` with two meanings (signature index; coinvariant maps), `Φ` both Schwartz function and datum `Φ_a` of (a); coinvariance paraphrased as "invariant under the first group" (Lean: `S` stable, onto, `G_{W,f}`-invariant, killed by the real Lie-algebra derivatives of the first group, `G_{X,f}`- and Lie-equivariant for `X`); (S2) "standard additive character" omits the sign `−1` (`IsStdChar ψ (−1)`); quantifiers over points, additive characters and archimedean families `θ` implicit; `ht` not defined in the chunk. NOT CHECKED: `IsWeil`, `IsThetaFunO`, `IsVacF`, `IsDer`, `IsStable`, `infHt`/`finHt` (used at name level). |

## Unit P6.S7.R21 — verdict: major

Lean read: `twisted_pairing_identity` (full body), `jetsAt_of_one`, `twistedJet_succ_eq_assembly`, `twisted_jets_assemble`,
`JetsAt`, `Big`, `defTot`, `IsTermVol`, `SumOKK`; `integral_eq_finClSum_avg` (statement and first 60 lines), `finCl_regroup`,
`finCl_regroup_prod`, `IsMeasDef`, `IsMeasLevDef`, `IsMeasLevW`, `AllSome`, `IsOpenCompactLevel`, `IsDefiniteSpace`, `gamOrd`,
`FinCl`, `ratFin`; `glue` (full), `one_term`, `pairP_rat`, `ArrowOK`, `LastOK`, `NearOK`, `FixAt`, `pairP`, `ptV`, `ptX`, `ext`,
`liftC`, `IsFinReal`, `exists_fine_chain`; `last_functional_compatible`, `pairing_of_points_expansion`, `real_average`,
`brPair_unique` (unitaryEquiv_eq_smul statement); `col_real`, `form_real`, `col_left`, `col_fix`, `psiC_right`, `form_aut`,
`col_chain`, `row_chain`, `col_near`, `row_near`, `defPer_eq`, `posDef_top`, `posDef_grid`, `isMeasDef_of_isTermVol`,
`exists_isTermVol`, `exists_vol`; `normalisedKernelExpansionSum_levelInvariant`, `levels_invariant`, `pairPts`, `classSum`,
`invGam`, `pairAt`, `first_row_invariant_under_twist`, `formC_mul`, `vertex_pair_points_transformation_law` (statement),
`gridBottomLevel_le_formLevel_largeDepth` → `levRow_zero_le`, `pde_ne_q_of_setting`.

Proof checks. L1: re-derived (continuity on the open sets `gJG_∞`, boundedness on the compact union, `m(F)<∞` from
P6.S5.R11.L2 at level `J` with `[K:J]m`, Fubini, right translation by `k∈G_∞`, comparison of fundamental domains,
P6.S5.R11.L2 for the average); correct; route differs from the archive (allowed; reported by the writer). L2: Steps 0-4
re-checked against `glue`/`one_term`/`pairP_rat`/`finCl_regroup_prod` (recursion of `w_l`, the expansion (sumV), the last
integral with `s(hk)=e(h)s(k)`, the rational invariance through `f^g_l` and the averaging remark `γ_f g k = γ g γ_∞^{-1}k`,
regrouping variable by variable): correct. L3: route via P5.S2.R20 matches `real_average`/`brPair_unique`; uses the
definiteness of `V_{m,m}` from a later lemma. L4: (iii) recursion `λ_{j+1}=σ_j^{-1}λ''` checked against `col_chain`
(`scal_free`, `scal_ne`). L5(e): checked against `first_row_invariant_under_twist` and `formC_mul`. R21: data of the
application of L2 checked line by line against lines 64-102 of `twisted_pairing_identity`; the identification of the right
side with `classSum` (`ptTop c m = finEmb(ptRow c m)`, `invGam`) checked.

Findings (draft):

- **F1 [major] L5(a)-(d) have no proof.** They are statement-read inputs (`expansionPairing_invariant_inner_vertex_level`,
  dom 328; `…_parabolic_basePoint`, 54; `…_innerVertex_level`, 82; `expansion_pairing_invariant_last_vertex_level`, 95;
  together 617, containing the TRACING QUEUE item `GlobalTheory.TopLevelInv.local_invariant`, 276). This is the bulk of the
  census estimate of the unit (6 of 8 pages). The ledger entry is honest (W3), but the unit is not finished (W5, W9).
  Could it be reconstructed? Yes in principle: the four statements have explicit Lean proofs; the writer of a follow-up
  chunk must trace `local_invariant` and split it into lemmas (W9). Not repairable in this review.
- **F2 [major] L5 statement hides its hypotheses.** "Let ch be a grid choice with its Hida setting" is not a defined
  notion; the Lean root assumes exactly: the level-character datum is based at `μ0` (`L.Is μ0`; core condition (H5)),
  `p_de, p'_de` prime to `Q_S q` (from the size conditions (H1): `pde_ne_q_of_setting`), and no prime of `Q_t` contains the
  absolute norm of the distinguished ideal `𝔠` (admissibility of the choice: `hi.guard t`). The draft's proof calls `𝔠`
  "the conductor ideal of K" and attributes everything to "the Hida setting". Fix: state the three conditions, and verify
  them in the proof of R21.
- **F4 [major] Wrong kernels in the recall of defPer.** The recall paragraph (used by L4(iii) and by the proof of R21)
  says the kernels are those of `fock(d_{1,j},P_col,j)`, `fock(d_{2,i},P_row,i)`; P6.S6.R08(c) and the Lean
  (`colKer`, `rowKer`: `W.fock … (movedVec t S d) (P j)`) use the moved vectors `mv(d_{1,j})`, `mv(d_{2,i})`. Same slip in the
  proof of L4(iii). Fix: insert `mv`.
- **F5 [major] L4(iv) cites results that do not contain the claims.** "The level groups are open compact
  (P6.S6.R10a)": R10a is a definition and states no such property; Lean proves it (`GridChoice.isCO_levTop`, dom 11,
  `GridChoice.isCO_levRow`, dom 4, through `openBdd_pr`, `congLev_open_compact`). "The nodes are totally definite
  (P4.S4.R00a: their negative index is 0)": the negative index of the nodes is an axiom of the grid datum (`G.isV`,
  `FunObj.node_isV` with `Node.neg`, used in `posDef_top`, `posDef_grid`), recorded only at name level in
  rem:P6.S6.R08.ledger; P4.S4.R00a gives only the compatibility of signatures with Gram matrices. Fix: cite the grid-datum
  axiom and add both to the Ledger with their Lean entry points.
- F6 [minor] L2 printed as a special case of `glue` (see table). Fix: drop finite-dimensionality, require continuity
  only for `l<N`, require in (d) continuity of the product, allow `N≥0` (Step 0 and Step 2 then treat `N=0` with `F`).
- F7 [minor] L4 assumes the published inputs, which none of its Lean roots needs. Fix: drop.
- F8 [minor] L1 regrouping clause: `f` with two meanings (fault (d)) and fixed letter. Fix: rename to `φ`.
- F9 [minor] L1 preamble and proof: finiteness of `Cl(V,K)` for an arbitrary open compact `K` is cited to P5.S2.R08a
  (lattice stabilisers) without the finite-index step; right invariance of `m` under `G_{V,∞}` is justified by
  "unimodular" without reference (trivial modular function on a compact subgroup suffices); P6.S5.R11.L2 is stated in the
  context of P6.S5 (definite space of the chain), its proof uses only total definiteness. Fix: add these sentences.
- F10 [minor] L3: the compactness of `G_{V_{m,m},∞}` comes, through the recall paragraph, from L4(iv) (a later lemma);
  the multiplicity-one step needs the canonical branching map to be a non-zero equivariant map (part of the ledgered
  input), not said. Fix: justify definiteness in the recall paragraph; say it.
- F13 [minor] `defPer`/`defTot` cited as P6.S6.R08(b) (three places); they are R08(c).
- F14 [minor] Terminology differs from P6.S6.R08/R10a for the same objects (W6, C.1 item 7): "volume datum of the term"
  (R08: term volume), "column m" for the vertices `V_{i,m}` (R08: row path at height `m`; the superscripts already say
  "row"), "grid choice ch" (the choice), "polynomial Fock vectors" (R08: polynomials `Q`), "theta space of t" (`H_X(t)`),
  "level datum admissible" (based at `μ0`), "conductor ideal of K" (`𝔠`). Fix: use the earlier names.
- F15 [minor] Fixed letters reused (C.1): index `a` (`a=xb`), twist `t` (step of the chain). P6.S6.R10a uses `μ`, `𝔦`;
  the neighbouring chunk P6_S7_c uses `t`, `𝖺`.
- F16 [minor] Ledger names not full or not existing (W7): `GlobalTheory.RealTypeOf.colFn_realType` (actual
  `GlobalTheory.RowClaim.RealTypeOf.colFn_realType`), `RealTypeOf.formTop_realType`, `psi_right`
  (`GlobalTheory.FunObj.psi_right`), `kerA_col_aut_cont` (`GlobalTheory.RowClaim.kerA_col_aut_cont`), `exists_avg_form`,
  `exists_real_point` (`GlobalTheory.TopIntegral.*`), `unitaryEquiv_eq_smul` (`GlobalTheory.BrUnique.*`); the embedding
  inputs actually used (`TopIntegral.exists_orthogonal_summand_embedding_hom`, `RealType.Emb_fin`, `RealType.Emb_mem_inf`)
  are not listed.
- F19 [minor] The class sum is defined "with representatives" without saying whether they are fixed; Lean uses fixed
  representatives (`Quotient.out`); by L2 the identity of R21 holds for every choice. Fix: say so.

Ledger justification. (i), (ii), (iii), (iv), (L3) items are small declarations (`pairVec_left` dom 2, `psi_right` 1,
`ker_rat_left` 3, `realActionOnVertexWeight_continuous` 2, `exists_vol` 1, `exists_embHom` 4, `weights_top_grid` 34,
`unitaryEquiv_eq_smul` 36, the arrow averages 27 and 20) whose proofs rest on fields of the grid datum, the Weil datum,
the coefficient models and the class representatives, none of which is unfolded in the paper (rem:P6.S6.R08.ledger,
rem:P6.S6.R10a.ledger). They can be reconstructed only after those structures are unfolded; the ledger is justified at
the present state of Part VI. (L5): see F1.

## Unit P6.S7.R22 — verdict: major

Lean read: `thetaLift_row_properties_conj` (full), `ConstK`, `LinK`, `Formula2K`, `SumRatK`, `FormulaAt`,
`SquareNonzero`, `SquareConv`, `Choice` (field `c : Fin m → Fin m → T → ℂ`), `rowTestLiftFormula_principalLevel`,
`formula2K`, `formulaAt_steps` (full), `scalar_calc`, `mem_xiVals`, `Bplus_smul_form`, `form_Th` (= the chain-vector field
`rowForm_Th`), `SquareSt.{WeilConvergence, LocalMatching, ThetaIntegralsAgree}`, `SquareComm.{ModInt, IsHaarFD, thetaInt,
finRel, IsTriple, IsMatch, algF, IsFinF, fockF}`, `MatchingAdjoints.{IsCoinvMap, IsIrred}`, `HasInfExp`, `ResEta`,
`IsHeckeChar`, `WeilTensorModels.ThetaIntegralsAgree`, `test_vector_at_datum_of_join`.

Proof checks. The proof follows `formula2K`/`formulaAt_steps` step by step: six eventual statements and `Big.and`;
`τ_i, z` from FlipAt; `σ, z'` from UnfoldAt; `κ` from JetsAt at `σ`; `ζ_t` from `mem_xiVals` with `xi_fin` (core
condition) and `FieldOK.chars.xi`; `M` from `exists_vol`, `M_β` from JetsAt, expansions from SumOK; `e1` (`form_Th` and
ProjAt), `e5` (FlipAt) with `Bplus_smul_form`, `e2` (UnfoldAt), `e3` (`vCore_eq`, JetsAt), `e4` (`v_K = s_AA·vCore` holds by
definition: `rfl`); `cTot_ne_zero_iff`; the final computation is `scalar_calc`, which I redid: with `p=(zc)^{-1}b`,
`b=z'^{-1}s u`, `u=κv`, `w=sv`, `e=zz'`: `e c p = zz'c(zc)^{-1}z'^{-1}sκv = κ w`. Correct.

Findings (draft):

- **F3 [major] (b) deviates from ConstK.** See table. Fix: state as P6.S6.R10c(c).
- F11 [minor] (c) "ψ_K(a,u) converges" for `ConvK(a,u)`. Fix: print ConvK with its meaning.
- F12 [minor] Square statements: letters `p` (two meanings), `Φ` (two meanings inside the statement of R22), fixed letters
  `f`, `r`, `ν`, `a`, `b`; coinvariance and irreducibility paraphrased loosely; (S2) omits the sign `−1`; implicit
  quantifiers over points, additive characters and archimedean families `θ`; `ht` undefined. Fix: rewrite the paragraph.
- F17 [minor] Remark R22.use: Lean names in running text (W7); "(S1) to (S3) are discharged … from published inputs",
  whereas `test_vector_at_datum_of_join` discharges them from the published inputs together with Theorem K and the local
  matching. Fix: move names to the Lean line, correct the sentence.
- (part of F14) "the chain condition of the Hida setting" for the identity `form(Θ_t y)=e_0 lift_t(y)`: in Lean it is the
  axiom `rowForm_Th` of the chain vector of the choice, under the chain condition `R.IsChain`; the chain vector is recorded
  at name level in rem:P6.S6.R08.ledger. Fix: say so. "(along column m and down the last column)" for the opposite path:
  fix to the row at height `m`. The proof uses `ν` as an index (fixed letter): fix to `l`.

## Completeness

Both units present in file order, labelled `res:P6.S7.R21`, `res:P6.S7.R22`, with `\Origin{F}` and `\Lean` lines; the
split lemmas `res:P6.S7.R21.L1` to `.L5` precede the proposition, each with an origin mark and a `\Lean` line whose first
entry is the root audited above. Ledger remark `res:P6.S7.R21.Ledger` present.

## Rules W1-W12 and density

No forbidden phrases, no em dashes, British spelling. W6/W7 findings above. Density: the L1 proof is at research density
(it re-derives the class formula with archimedean averages from P6.S5.R11.L2 in ten lines; no textbook material to cut);
L2's proof is long but every step is a computation needed by the statement; the square-statement paragraph is a
statement pass, required by W2. Nothing to cut.

## Fix list (exact)

F1: not repairable here (trace `GlobalTheory.TopLevelInv.local_invariant` and the four `expansionPairing_invariant_*`
lemmas in a new chunk). F2-F19: repaired in place (see REVIEW RESPONSES in the evidence file).

## Post-repair status (after the referee's edits; build `--name P6_S7_d`: OK, 16 pages, 0 undefined control sequences, 0 multiply defined labels, 59 undefined references, all to labels of other chunks or of unwritten Parts IV, V and Appendix A)

| id | verdict after repair |
|---|---|
| P6.S7.R21.L1 | EXACT |
| P6.S7.R21.L2 | EXACT (hypotheses now those of `glue`, `N≥0`) |
| P6.S7.R21.L3 | EXACT |
| P6.S7.R21.L4 | EXACT (no superfluous hypothesis; moved vectors) |
| P6.S7.R21.L5 | EXACT (three Lean hypotheses printed) |
| P6.S7.R21 | EXACT |
| P6.S7.R22 | EXACT for (a)-(e); square statements unfolded down to `IsWeil`, `IsThetaFunO`, `IsVacF`, `IsDer`, `IsStable`, `IsInfFam` and the local heights, which remain NOT CHECKED (named only) |

Open after repair: F1 (L5(a)-(d), the deep part of R21, statement-read; tracing of `GlobalTheory.TopLevelInv.local_invariant` required); the twist letter `t` (C.1 fixed letter) left for the section editor, since P6.S6.R10a uses `μ` and the other chunks of P6.S7 use `t` or `𝔱`.
