# Referee 4 report (independent referee 1 of 2, 9 Dec 2026): P7_S5_d

Scope: the 14 results of my list (`res:P7.S5.R13.L25`--`L34` added in the third pass; `L20`, `L23` with statements changed in the third pass; `res:P7.S5.R13.D2`, `L37` added in the fourth pass). Statements audited blind against the Lean (sig, then src of every structure and predicate used). Proofs read against the Lean proof bodies and the lemmas they call; key computations redone. Details and pasted Lean: `sections/P7_S5_d.evidence.md`, section `REFEREE 4`.

Build `P7_S5_d_ref4`: OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels; undefined references only to labels of `label_index.tsv` and to `eq:P7S5c-hg`, `eq:P7S5c-std` (equations of `P7_S5_c.tex`); 32 overfull boxes > 10pt (max 92pt, pre-existing). 0 non-ASCII bytes, CRLF kept. All Lean names of the 14 results (148, plus the 2 pointers added in D2) exist in `index/decls.sqlite`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P7.S5.R13.L25 | `Formalism.L2.Th1.H.gaussSumEighthPower` | EXACT | (a) = `GaussEighth`/`IsQuadFn` (with `nondeg`), (b) = `GaussDegenerate`/`IsQuadFn0` | none |
| res:P7.S5.R13.L26 | `Formalism.L2.Th1.H.TripleFormula_proof` | EXACT | matches `TripleFormula`, `TripleEighth`, `TripleData` (six indices), `tripleMu`, `psiT`, `IsReps` (`relIdx Λ₁ Λ₂ = [Λ₂:Λ₁∩Λ₂]`). Minor: the objects `U^H`, dual, semicharacter, `I^{H,alpha}` are defined in the paper on `C^W`, the lemma is on a general complex vector space `V` (as in the Lean) | parenthesis: the formulas are read on `V` |
| res:P7.S5.R13.L27 | `Formalism.L2.Th1.H.UnitaryConstant_proof` | EXACT | matches `UnitaryData` (all 10 fields), `IsLat`, `AtMostLine`, `latA`, `phiC`/`cayC`, `gaussC`, `UnitaryIndex`, `UnitaryGauss`, `UnitaryEighth`. Minor: as for L26, `Th(H,alpha,Lambda)` etc. on `V` | parenthesis: the formulas are read on `V` |
| res:P7.S5.R13.L28 | `Formalism.L2.Th1.H.kernelRatio` | EXACT | `StdData` = (S1)--(S5) with `omega_0 ∈ L`, `omega_0/2 ∉ L`; `kernel4`; direction `det(g₀.symm.trans g₁) = det(g_1 g_0^{-1})` | none |
| res:P7.S5.R13.L29 | `unimodular_local_standard` | EXACT | `PI.UnimodLocStd`, `CmOK`, `cmL`, `cmTheta`, the three index conditions in the right direction | none |
| res:P7.S5.R13.L30 | `Formalism.L2.Ker.KS.kappaAt` | EXACT | `Base.KappaAt` (isometry `u`, both relative indices finite, `p ∤` the index of `u(Λ^g)`), `KapChoice.kappa` as a finitary product over `SplitK` primes | none |
| res:P7.S5.R13.L20 | `GlobalTheory.T.normalisedThetaFamily_normalised_all_places` | EXACT | `LatAt` with `hSc (area)⁻¹` and `LocNorm` field by field; the seam of the Lean is a re-indexing of coordinates, not printed (harmless) | none |
| res:P7.S5.R13.L23 | `GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime` | EXACT | `IsDgen`, `StdBases`, `IotaExt`, modulus `ι(i√d)`, `hSc (area)⁻¹`, frame matrix through `chgB` | none |
| res:P7.S5.R13.L31 | `GlobalTheory.KerJ.unUnit_of_mtType` | EXACT | `MtType` (i), (ii) and `UnUnit` = (K1) | none |
| res:P7.S5.R13.L32 | `GlobalTheory.KerTieEntire.kerTie_entire` | EXACT | `Differentiable ℂ ((t.O u μ).Th i c c')` for `i < m` | none |
| res:P7.S5.R13.L33 | `GlobalTheory.PdvKm.frameWeightPolyDivByDet_proof` | EXACT | `WtDiv` (infinite field, `k τ ≤ ν τ r`, `WtPol`, `frDet`) | none |
| res:P7.S5.R13.L34 | `GlobalTheory.PdvKm.vqTie_kerEntC'` | EXACT | `kerEntC` unfolded (`polV`, `twB`, `evP`, `ValQ`, `evC`); (a) = `VQTie` with `shh`; (b) = `kmapRat_kerEntC'` with `KerEntTied.RK` (used labels) and `KmapRat` = (K2) | none |
| res:P7.S5.R13.D2 | `Formalism.L2.Ker.KerEntTied` | DEVIATION | (1) (b) used "lies over a row point", defined only later (`L43`) and there only when the tilt of `d` is valid and `pi_u ∉ P`; the Lean `OverRow`/`AtRow` uses the top frame `topFrA`, a chosen frame of the tilted lattice otherwise. (2) The ties `glob_σ` (seam's `sigma_0`), `glob_xi` (`i_E` carries `xi_0` to the host's `xi_0`) and the validity `pr_ok` of the prime datum were not stated | notion defined in place in (b) with both cases and pointers `OverRow`, `topFrA`; "valid prime datum"; the `sigma_0`/`xi_0` ties added |
| res:P7.S5.R13.L37 | `GlobalTheory.KerJ.ColSideHyp.g_not_mem_Qp` | EXACT | `ColSide` (only `sel`, `bad` used), `Q_rec`, `QE`, `Qprime`, `GoodPl`, `IsSel` | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P7.S5.R13.L25 | SOUND | -- | follows `gaussSumEighthPower` (quaternion maps, Lagrange) and `degenerateGaussSum` (radical quotient); all identities recomputed | -- |
| res:P7.S5.R13.L26 | SOUND | minor | (b): "comparing coset counts" stood for the counting of `TripleConj_proof` (`Tri.card_idx`, `Tri.big_swap`, `h1`--`h3`, `hcard`, dom 9), a small but real argument | the count written out: `T_sum=[Big:Triv]·Σ_{Pairs/Big}ψ_T`, `[Big:Triv]=[Λ1∩Λ3:Λ123]`, the swap, multiplication by `[Λ1:Λ123]`, index equality of `res:P6.S2.R08.L2` (b) |
| res:P7.S5.R13.L27 | SOUND | minor | analytic steps are written out (Cayley diagonalisation, diagonal and unfolding integrals, master identity, self-dual covolume via `δ=-id`, `A^*=-δA`); pointers `KerPTh_of`, `fundamentalDomainExists`, `kernelTermShift`, `ud_isQuadFn` cover routine checks. Only the domain of the objects (see statement) | statement parenthesis |
| res:P7.S5.R13.L28 | SOUND | minor | follows `KernelRatio_of`; the line property of `Th(H,β,Λ_a)` is cited from a paragraph of the proof of `res:P6.S2.R08.L5` rather than from a statement | none (the cited paragraph says exactly this) |
| res:P7.S5.R13.L29 | SOUND | -- | long proof (dom 191) given as a sketch in which every step and intermediate claim is on the page (good generator, local representation in two cases, Newton lift, rational secant, quasi-reflections, prime-to-`l` index, avoiding eigenvalue 1); pointers are to small computational lemmas. Computations redone | -- |
| res:P7.S5.R13.L30 | SOUND | -- | follows `kappaAt_of` (split / non-split); both cases recomputed | -- |
| res:P7.S5.R13.L20 | SOUND | -- | Step 2 is `locNormMM` line by line (`L29`, `L30`, `L28`, `stdDataCm`); Step 3 pointers `local_norm_power` (42) and `local_norm_intertwiner` (19) state exactly the block-power and intertwiner steps, whose content (product kernels; `L26` and index bookkeeping) is on the page | -- |
| res:P7.S5.R13.L23 | SOUND | -- | unchanged since 2 Dec; (E1)--(E7) checked; the frame-matrix sum and the (E7) collapse recomputed; pointers dom ≤ 14 with matching statements | -- |
| res:P7.S5.R13.L31 | SOUND | -- | follows `unUnit_of_mtType`; (U1)--(U3), the class-group step, `|det B|=ν_τ(d(L_0,L))` and the cancellation recomputed | -- |
| res:P7.S5.R13.L32 | SOUND | -- | follows `kerTie_entire`/`kerFin_entire` | -- |
| res:P7.S5.R13.L33 | SOUND | -- | follows `dk_dvd_wtPol`, `gdet_pow_dvd_dualWeyl`, `frameWeightPolyDivByDet_proof` | -- |
| res:P7.S5.R13.L34 | SOUND | -- | (a) by `L33`, `res:P6.S2.R04`, `res:P6.S2.R05`; (b) by `res:P6.S2.R08` (i), whose hypotheses are all supplied (Fock tie `unf`, `L32`, (RK), (a)) | -- |
| res:P7.S5.R13.D2 | (definition, no proof) | -- | see statement audit | -- |
| res:P7.S5.R13.L37 | SOUND | -- | follows `g_not_mem_Qp` step by step | -- |

No blocker, no major, no outline among the 13 proofs.

## LEDGER REMARKS

Two remarks titled "Ledger" remain, both outside my list, re-read against the Lean:
- `res:P7.S5.R13.L9.ledger`: (RK) of `L10` (c), entry `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (dom 6); (Pin) of `L10` (d), entry `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (dom 40). Sizes confirmed.
- `res:P7.S5.R13.ledger`: stabiliser kernel law for (K3), `GlobalTheory.T.classSum_term_law_stabiliser_target` (dom 243) = `GlobalTheory.KerJ.term_law` (dom 242). Size confirmed.
Their statements that `L32` (entireness), `L33`/`L34` ((K2)), and `D2`, `L37` (part of the proof of `L9`) are proved agree with my review. No inherited items (neither remark cites a Ledger of another file). Nothing restored; nothing removed.

## CHANGED BY THE REFEREE

res:P7.S5.R13.D2
res:P7.S5.R13.L26
res:P7.S5.R13.L27

(`D2`: definition corrected; `L26`, `L27`: one clarifying parenthesis each in the statement, content unchanged. Proof text changed only in `L26` (b).)

## REQUESTS TO OTHER FILES

- `P7_S5_b.tex` (`res:P7.S5.R05.D1` (b), (d)) and `P6_S2.tex` (`res:P6.S2.R08.L2`): the translations, dual, semicharacters, theta spaces and intertwining operators are defined on `C^W` only, while `res:P7.S5.R13.L26`, `L27` (and their Lean) use them on a general complex vector space; the editors may state the definitions for an arbitrary complex vector space.
- `P7_S5_d.tex`, `res:P7.S5.R13.L43` (referee 2): its definition of "lies over" prints only the frame `diag(liftFr(d)_P, pi_u)`; the Lean `AtRow` uses `topFrA`, which equals it only when the tilt of `d` is valid and `pi_u ∉ P` (true under the hypotheses of `L43`). `D2` now states the general notion.
