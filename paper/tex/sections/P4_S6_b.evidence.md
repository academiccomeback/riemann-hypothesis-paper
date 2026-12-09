# Evidence for P4_S6_b (units P4.S6.R06 to P4.S6.R09, with helper lemmas P4.S6.R06.L1--L3)

Chunk 2 of 2 of Part IV, Section 6 ("Theorem K: local matching").
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P4_S6_b.tex`.
Census sources: `audit_C11#C11-R32` (`P4.S6.R06`), `audit_C11#C11-R33` (`P4.S6.R07`), `audit_C11#C11-R34` (`P4.S6.R08`), `audit_C11#C11-R35` (`P4.S6.R09`).

---

## Root Checks

1. **`P4.S6.R06` (`res:P4.S6.R06`, preceded by `res:P4.S6.R06.L1`--`L3`)**: First Lean root `PositivityTheory.BernsteinRamification.Close.finRam` proves `PositivityTheory.ThK.FinRam` (= `FinAt fun ... X v => v ∈ X.T`), which unfolds to `IsZetaAt` on `Geo`, `Chars`, `Rep` at ramified places `v ∈ X.T`. Matches the unit statement verbatim. Helper lemmas `.L1`--`.L3` decompose the TRACING QUEUE entry `GlobalTheory.CompanionTheory.SplitNarrow.ramMaps_of` (narrow Bernstein irreducibility, ramified local zeta maps `p_ram`/`p'_ram`, and the split-place linear model dictionary).
2. **`P4.S6.R07` (`res:P4.S6.R07`)**: First Lean root `PositivityTheory.ThK.kFin_of` proves `GlobalTheory.ThK.KFin`, which combined with `GlobalTheory.ThK.KReal` (`P4.S6.R04`) via `GlobalTheory.ThK.matching_of_parts` / `PositivityTheory.ThKG.agree_of_leaves` produces `LocalMatching`. Matches the unit verbatim.
3. **`P4.S6.R08` (`res:P4.S6.R08`)**: First Lean root `PositivityTheory.BernsteinRamification.Close.kCoinv` proves `GlobalTheory.ThK.KCoinv` (`Coinv`); sibling roots `PositivityTheory.BernsteinRamification.Close.soCoinv` (`SoCoinv`), `GlobalTheory.ThK.MatchEx` (`PositivityTheory.ThKClose.matchEx_of`), and `PositivityTheory.ThKG.PolDense` (`GlobalTheory.ThK.Dbl.polDense`) supply the remaining clauses of the proposition (alongside continuity from `WeilConv` and `SoCont`).
4. **`P4.S6.R09` (`res:P4.S6.R09`)**: First Lean root `PositivityTheory.Sph.theta_kills_cusp_forms_spherical` proves `PositivityTheory.ThKF.Kills` (for all pure tensors with `R.p f = 0` or `Rf.p v (φ v) = 0`, and symmetrically on `S_o`), and `PositivityTheory.ThKF.factor_of` proves `GlobalTheory.ThK.Factor` (vanishing on polynomially matched data matched with `0`). Both statements are present in parts (a) and (b) of `res:P4.S6.R09`.

---

## Lean Declarations Read

### Helper Lemmas `P4.S6.R06.L1`--`L3` and Theorem `P4.S6.R06` (`res:P4.S6.R06`)
- `PositivityTheory.BernsteinRamification.Close.finRam` (`Development/WeilBound/CoreStatements/TemperedRepresentationTheory/BernsteinNarrowness/BernsteinClosure/RamifiedMultiplicityOne.lean:18-20`) — PROOF-READ.
- `PositivityTheory.ThK.FinRam` (`Development/WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting/FinSplit.lean:31-32`) — STATEMENT-READ.
- `PositivityTheory.BernsteinRamification.finRam_of_geo` (`Development/WeilBound/CoreStatements/TemperedRepresentationTheory/BernsteinNarrowness/RamifiedMultiplicityOneOfGeometricFiltration.lean:32-34`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.SplitNarrow.finRam_of_narrow`, `indIrredNarrow_of`, `onto_of_irred`, `ramMaps_of`, `finRam_of` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/IsSmoothCharOfCondLE.lean:48-179`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.SmGL.Bernstein.prod₂_detRep_isIrreducible` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/Imports.lean:16-38`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.SmGL.Bernstein.exists_diagonal_sizeMatrix`, `mackey_maps_proportional` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/JacquetInducedTwoCharacters.lean:39-80`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.CellOff.offCell_eq_zero` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CellFunctorNonscalarOffdiag.lean:390-395`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.CellDiag.diag_cell_at_most_one_map` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CellFunctorScalarDiagonal.lean:98-113`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.SplitFrob.not_dichotomy` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/InducedTwoCharactersNotScalar.lean:141-158`) — PROOF-READ.
- `GlobalTheory.T.filtration_unique_subquotient` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/FiltrationUniqueSubquotientStatement.lean:8-10`) and `GlobalTheory.CompanionTheory.Filtration.intertwining_proportional` (`FiltrationUniqueSubquotient.lean:1-147`) — PROOF-READ.
- Statement modules read for `Bernstein`: `JacquetInducedTwoCharactersStatement.lean`, `CellFunctorNonscalarOffdiagStatement.lean`, `CellFunctorScalarDiagonalStatement.lean`, `InducedTwoCharactersNotScalarStatement.lean`, `AdmissibleUnitarySemisimpleStatement.lean`, `OmegaEquivInducedFibreStatement.lean` — STATEMENT-READ.
- `JacquetOfInducedFiltration.lean`, `IsUnitarisableDegenerateSeries.lean`, `NontrivialSubrepresentation.lean`, `IsAdmissibleDegenerate.lean` — PROOF-READ.
- `PositivityTheory.ThK.SplitLoc.ramMaps_of`, `exists_compact_avg`, `finsum_cells`, `shells_left`, `shells_right`, `integrable_zint`, `exists_bump`, `upperProjection_blockUpper_transpose`, `lowerProjection_blockUpper`, `pRam_mem`, `pRam'_mem`, `pRam_ne_zero`, `pRam'_ne_zero` (`Development/WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting/ExistsUpperProjectionInverseTranspose.lean:150-751`) — PROOF-READ.
- `GlobalTheory.SBUniform.exists_bound_period` (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/EventuallyDeepSubset.lean:95-163`) — PROOF-READ.
- `PositivityTheory.ThK.SplitDict.split_place_dictionary`, `vacuum_image_intertwiner`, `vac_Bar`, `model_Bar`, `model_alt` (`Development/WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting/PfDict.lean:349-511`) — PROOF-READ.
- `PositivityTheory.ThK.SplitAsm.core` (`Development/WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting/SplitFin.lean:33-124`) — PROOF-READ.
- `PositivityTheory.ThK.SplitAsm.split_character_facts` (`Development/WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting/SplitCharacterFacts.lean:82-112`) — PROOF-READ.
- `LocalDef.lean`, `SplitLoc.lean`, `SplitAsm.lean` (`lines 1-74`) — PROOF-READ (definitions).
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsZetaAt` (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean:448-457`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `GlobalTheory.SplitFlip.shellSum`, `bigP`, `smallP` (`Development/AbelianVarietyTheory/Definitions/Divisors/RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:420-850`) — STATEMENT-READ / DEFINITIONS READ IN FULL (together with `bigZetaIntegral_eq`, `smallP_eq`).

### Theorem `P4.S6.R07` (`res:P4.S6.R07`)
- `PositivityTheory.ThK.kFin_of` (`Development/WeilBound/CoreStatements/CompactAveragingSplitting/EigenvectorLifting/FinSplit.lean:37-49`) — PROOF-READ.
- `GlobalTheory.ThK.KFin` (`Development/AbelianVarietyTheory/Definitions/Divisors/MatchingOfParts.lean:32-35`) and `GlobalTheory.ThK.matching_of_parts` (`MatchingOfParts.lean:40-44`) — PROOF-READ.
- `PositivityTheory.ThKG.agree_of_leaves` (`Development/WeilBound/ThetaLifts/AgreeOfLeaves.lean:7-9`) — PROOF-READ.
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.LocalMatching`, `IsFinMaps`, `FinMaps` (`WeilTensorModels.lean:409-418, 458-471, 581-584`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `PositivityTheory.Sph.howeInert`, `GlobalTheory.CompanionTheory.KCoNarrow.finSplit_of_narrow` (in `FinSplitOfNarrow.lean`), `GlobalTheory.ThK.KReal` (`MatchingOfParts.lean:28-31`) — STATEMENT-READ.

### Proposition `P4.S6.R08` (`res:P4.S6.R08`)
- `PositivityTheory.BernsteinRamification.Close.kCoinv`, `soCoinv` (`RamifiedMultiplicityOne.lean:9-14`) — PROOF-READ.
- `GlobalTheory.ThK.KCoinv` (`MatchingOfParts.lean:16-19`), `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Coinv` (`WeilTensorModels.lean:507-513`), `PositivityTheory.ThKF.SoCoinv` (`CartanConj.lean:80-83`) — STATEMENT-READ.
- `GlobalTheory.CompanionTheory.KCoNarrow.kCoinv_of_narrow`, `irr_gen_narrow`, `irr_ind_narrow`, `irrSt_narrow`, `kCoinv_of_ne` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/KCoinvOfNarrow.lean`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.SoCoinvNarrow.soCoinv_of_narrow`, `irr_gen`, `irr_ind`, `irrF`, `soCoinv_of` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/SoCoinvOfNarrow.lean`) — PROOF-READ.
- `PositivityTheory.KCo.nu_statement` (`Development/WeilBound/CoreStatements/LocallyConstantCoinvariants/ContinuousFinId.lean:198-268`) — PROOF-READ.
- `PositivityTheory.KCo.surjectivity_statement` (`Development/WeilBound/CoreStatements/LocallyConstantCoinvariants/PfSurj.lean:1-332`) — PROOF-READ.
- `PositivityTheory.KCo.section_statement` (`Development/WeilBound/CoreStatements/LocallyConstantCoinvariants/PfDictSec.lean:1-151`), `PositivityTheory.KCo.action_uniqueness` (`PfActs.lean:55-166`) — PROOF-READ.
- `PositivityTheory.KCo.so_statement`, `eigen_kill`, `mem_so`, `so_stable` (`Development/WeilBound/CoreStatements/LocallyConstantCoinvariants/SoStatement.lean:1-200`) — PROOF-READ.
- `PositivityTheory.KCo.dictSt_of` (`LmOfLinBar.lean:171-182`), `PositivityTheory.ThKG.StdDict.dictX` (`VacuumImageIntertwiner.lean:410-411`) — STATEMENT-READ (wrapper signatures over `section_statement`/`action_uniqueness`).
- `LocConstChar.lean`, `EqZeroOfLocW.lean`, `ActsFormula.lean`, `ExistsExtZ.lean`, `ExistsFull.lean`, `FullOfSoLoc.lean`, `SmIndCoinvariants.lean` — PROOF-READ.
- `GlobalTheory.ThK.MatchEx` (`CTSmallCone.lean:203-209`) — STATEMENT-READ / DEFINITION READ IN FULL.
- `PositivityTheory.ThKClose.matchEx_of`, `Partner.Fam.sb`, `Partner.partner_of_big`, `Partner.partner_of_small`, `Partner.match_of_polMatch` (`Development/WeilBound/ThetaLifts/WeilDomination/MatchEx.lean:1-162`) — PROOF-READ.
- `GlobalTheory.ThK.PolData`, `WeilConv`, `SoCont`, `IsPair` (`CTSmallCone.lean:28-41, 153-171`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `PositivityTheory.ThKG.PolDense` (`Development/WeilBound/ThetaLifts/ConeHypotheses/PolDense.lean:17-21`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.polDense` (`Development/WeilBound/ThetaLifts/LatticeBasics/PolDense.lean:11-36`), `GlobalTheory.PolDense.pol_dense` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/PolynomialFockDenseArchimedeanSchwartz.lean:42-69`), `GlobalTheory.ThK.Dbl.Dense.posDef_cartan` (`DenseM.lean:39-71`), `exists_gauss`/`exists_vacuum` (`DenseG.lean`), `SchwartzFunctionalEqZeroOfDense.lean`, `ExistsIsGauss.lean` — PROOF-READ.

### Proposition `P4.S6.R09` (`res:P4.S6.R09`)
- `PositivityTheory.Sph.theta_kills_cusp_forms_spherical` (`Development/WeilBound/ThetaLifts/SphericalLattices/ThetaKillsCuspFormsSpherical.lean:154-204`) — PROOF-READ (full proof read together with `killFin3`).
- `GlobalTheory.ThK.Factor` (`CTSmallCone.lean:224-228`), `PositivityTheory.ThKF.Kills` (`CartanConj.lean:130-137`) — STATEMENT-READ.
- `PositivityTheory.ThKF.factor_of`, `so_proj`, `vanish` (`Development/WeilBound/ThetaLifts/CartanFactorisation/Factor.lean:1-179`) — PROOF-READ.
- `PositivityTheory.ThKF.unimodularity_holds` (`Unimod.lean:102-109`), `clsV`, `clsV'`, `pure_soK` (`Kills0Of.lean:1-53`), `pureAct` (`TensOfEval.lean:106-119`), `exists_section`, `desc`, `tens_eq_map` (`ExistsPureML.lean`), `tens_max` (`TensMax.lean`), `tens_join` (`TensJoin.lean`), `L2.eq_zero`, `L2.skew` (`IntegrableOnRight.lean`), `RadOfZero.lean`, `AdmDef.lean` — PROOF-READ.
- `PositivityTheory.ThKF.killInf'` (`KillInf.lean:18-151`), `PositivityTheory.ThKF.Unit.radMax_of`, `radMax_pair` (`FockSecondActionMatrixUnitEq.lean:1-258`), `PositivityTheory.ThKR.Join.joinTri_of`, `join_pair` (`JoinTriOf.lean:1-114`), `PositivityTheory.ThKF.A.archLie_of`, `archUniq`, `archOp` (`ArchimedeanEvaluationVector.lean:1-417`), `maxFinP`, `maxInfP` (`RinfZero.lean`) — PROOF-READ.
- `PositivityTheory.Sph.sphSplit_geo` (`SphSplitGeo.lean:97-99`), `SphSplitOf.lean` (`sphAt_of`, `irrAt_of`), `ThetaSubSup.lean` (`Stab.sup_ne`, `maxFinT_of`), `GenOf.lean` (`gen_of`), `ProperKilled.lean`, `HoweInert.lean` (`sphTri_of`), `HoweDualityUnramifiedAllPlaces.lean` (`sphTri`), `ExistsFixedSum.lean` (`vacInert`) — PROOF-READ.

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **`P4.S6.R06`**: The blueprint sketch omitted the explicit character and determinant factor $\beta_v(\det h)\abs{\det h}_v^{-a/2}$ outside $Z_v(\Phi)(h)$ (`bigP` evaluates `bigF` on `omA \nu \beta 1 h \Phi`, proved equal to the pulled-out formula in `bigZetaIntegral_eq`). Also, `GlobalTheory.CompanionTheory.SplitNarrow.ramMaps_of` requires narrow irreducibility (`a > a'` and smooth unitary characters) rather than general `SplitLoc.IndIrred`, and $\iota$ vs $\iota'$ have opposite polarisations (first-factor type vs bar/dual type). All restored verbatim from Lean.
2. **`P4.S6.R07`**: In `LocalMatching` (`matching_of_parts`), the spherical vacuum condition $p_v(\varphi_v^0)=p'_v({\varphi'_v}^0)\ne 0$ holds for every $v\notin T$ (both inert and split places outside $T$), and the zeta-integral criterion applies at every $v\in T$ (which automatically satisfies $v\in P$ by goodness of $X$). Written verbatim from Lean.
3. **`P4.S6.R08`**:
   - In `Coinv` (`P4.S6.R08`~(a)(ii)), full-rank lifting holds for *every* $F$-embedding $\tau:E\to F_v$ at a good place $v$ (not only $\tau_1$ at $v_1$).
   - `PositivityTheory.BernsteinRamification.Close.soCoinv` (`PositivityTheory.ThKF.SoCoinv`) supplies clause (a)(v): any $\varphi'\in \operatorname{span} S_{o,v_1}$ lying in $\mathrm{aug}_{U(V')(F_{v_1})}$ already lies in the subspace generated by $\Weil'(g',1)\zeta-\zeta$ with $g'\in U(V')(F_{v_1})$ and $\zeta\in S_{o,v_1}$. (This was implicit in the blueprint's `lean_roots` and is required for `P4.S6.R09` Case 3.)
   - In `MatchEx` (b)(iii), any polynomially matched pair $(\Phi,\Phi')$ with $\Phi'\in S_o$ also satisfies $\Phi\in \mathrm{PolData}$ and $\Phi'\in \mathrm{PolData}'$; included explicitly.
   - In `PolDense` (c), `PositivityTheory.ThKG.PolDense` establishes archimedean polynomial Fock density for an arbitrary hermitian/skew-hermitian pair `(X_0, W_0)` with compatible good model `M_0`, while archimedean continuity of $I$ holds under Weil's convergence range (`WeilConv`, which covers $(V,W)$) and sequential continuity of $I'$ holds on $S_o$ (`SoCont`). Stated separately without conflating topologies on $S_o$.
4. **`P4.S6.R09`**: Both `Factor` (`PositivityTheory.ThKF.factor_of`) and `Kills` (`PositivityTheory.Sph.theta_kills_cusp_forms_spherical`) are proved in Lean and stated as (a) and (b). For $I'$, `Kills` explicitly assumes $\varphi'_{v_1}\in\operatorname{span} S_{o,v_1}$, and `factor_of` bridges arbitrary $\Phi'\in S_o$ via the linear projection $\pi_{v_1}$ (`so_proj`) onto $\operatorname{span} S_{o,v_1}$.

---

## Extra Dependencies Used (beyond each unit's `deps` in `results_part4.jsonl`)

All extra references point strictly earlier in Part IV or to Appendix A:
- `P4.S6.R06` (`deps: ["P4.S1.R03", "A.7.1"]`): also cites `P4.S1.R01` ($\psi_v$ unramified on $P$), `P4.S1.R02` (split bases at $v\in P$), and `P4.S6.R01` (admissible triple).
- `P4.S6.R07` (`deps: ["P4.S5.R03", "P4.S5.R04", "P4.S6.R04", "P4.S6.R06"]`): also cites `P4.S6.R01`.
- `P4.S6.R08` (`deps: ["P4.S6.R01", "P4.S6.R07"]`): also cites `P4.S1.R01`, `P4.S1.R02`, `P4.S1.R03`, `P4.S1.R05` (`WeilConv`), `P4.S1.R06` (`S_o`, `SoCont`), `A.5.1` (Mackey orbit induction on full-rank strata), and `A.7.1` (smooth-induction coinvariants and `P4.S6.R06.L1`).
- `P4.S6.R09` (`deps: ["P4.S1.R05", "P4.S1.R06", "P4.S5.R03", "P4.S5.R04", "P4.S6.R04", "P4.S6.R06", "P4.S6.R07", "P4.S6.R08"]`): also cites `P4.S6.R01`, `A.5.10` (Howe's unramified theorem / spherical generator at inert places), and `A.5.11` (Fock-tensor realisation in archimedean radial-maximality / join-irreducibility).

---

## STATEMENT PASS (`Ready C` units: `P4.S6.R06`, `P4.S6.R08`, `P4.S6.R09`)

| Lean identifier | Unfolded mathematical meaning in `P4_S6_b.tex` |
|---|---|
| `FinRam`, `IsZetaAt` | Existence of non-zero quotient $\Pi_v$, surjective $\C$-linear maps $p_v,p'_v$ killing augmentations, $U(W)(F_v)$-irreducibility/compatibility, and models $\iota,\iota'$ sending vacuum vectors to integral-matrix indicators such that $p_v(\varphi)=p'_v(\varphi') \iff Z_v(\iota\varphi)=Z'_v(\iota'\varphi')$ for $v\in T$ (`res:P4.S6.R06`). |
| `shellSum`, `bigP`, `smallP` | Explicit Cartan-cell sum $Z_v(\Phi)(h)$ with prefactor $\beta_v(\det h)\abs{\det h}_v^{-a/2}$ and convergent $\GL_{a'}(F_v)$-integral $Z'_v(\Psi)(h)$ with prefactor $\alpha_v(\det h)\abs{\det h}_v^{a'/2}$. |
| `Coinv` | Exactness $\ker p_v=\mathrm{aug}_{U(V)(F_v)}$, $\ker p'_v=\mathrm{aug}_{U(V')(F_v)}$; full-rank lifting for all $\tau:E\to F_v$ into $S_{o,\tau}$; factoring of augmentation-killing functionals through $p'_v$; and global $\Weil'(\gamma)$-stability of $S_o$ at every good place $v\notin T$ splitting completely over $\Q$ (`res:P4.S6.R08`~(a)(i)--(iv)). |
| `SoCoinv`, `augAt`, `augOn` | Every $\varphi'\in\operatorname{span} S_{o,v_1}\cap\mathrm{aug}_{U(V')(F_{v_1})}$ lies in $\mathrm{span}\{\Weil'(g',1)\zeta-\zeta : g'\in U(V')(F_{v_1}),\ \zeta\in S_{o,v_1}\}$ (`res:P4.S6.R08`~(a)(v)). |
| `splitPrime` | The prime ideal $\mathfrak P\subset\cO_E$ above $v$ induced by $\tau:E\to F_v$, i.e., $\ker(\mathsf z\in\cO_E\mapsto\tau(\mathsf z)\bmod\fp_v)$. |
| `PolData`, `PolMatch`, `Match`, `MatchEx` | Finite sums of pure polynomial Fock tensors; polynomial matching over a finite set $S'\supseteq T$ in $\Pi_\infty\otimes\bigotimes_{v\in S'}\Pi_v$; limits in the archimedean Schwartz topology with fixed finite components; and existence/membership of matched partners (`res:P4.S6.R08`~(b)). |
| `PolDense`, `WeilConv`, `SoCont` | Density of $\mathrm{Pol}(M_0)$ in $\mathcal S((X_0\otimes W_0)_\infty)$ for any good pair $(X_0,W_0)$, archimedean continuity of $I$ in Weil's convergence range, and sequential archimedean continuity of $I'$ on $S_o$ (`res:P4.S6.R08`~(c)). |
| `Factor`, `Kills` | Vanishing of $I(\Phi)$ (resp.\ $I'(\Phi')$) whenever $\Phi$ (resp.\ $\Phi'\in S_o$) is polynomially matched with $0$, and vanishing on killed pure tensors (`res:P4.S6.R09`). |

No Lean identifier or census label remains in any printed statement or prose passage.

---

## DELEGATED TO THE FORMALIZATION (routine verifications of kind (c))

20 unique declarations (22 inline `\LeanRef` calls in `P4_S6_b.tex`):

1. `GlobalTheory.CompanionTheory.SmGL.Bernstein.exists_diagonal_sizeMatrix` — PROOF-READ (`JacquetInducedTwoCharacters.lean:39-57`); uniqueness and existence of the diagonal $2\times 2$ cell matrix indexed by $c_{12}=0$.
2. `GlobalTheory.CompanionTheory.CellDiag.diag_cell_at_most_one_map` — PROOF-READ (`CellFunctorScalarDiagonal.lean:98-113`); any two intertwiners from the $1$-dimensional diagonal cell evaluation quotient to $\rho$ are linearly dependent.
3. `GlobalTheory.T.filtration_unique_subquotient` — PROOF-READ (`FiltrationUniqueSubquotientStatement.lean:8-10`, wrapping `Filtration.intertwining_proportional`, `FiltrationUniqueSubquotient.lean:53-145`); ascending a finite filtration whose off-diagonal successive quotients admit no non-zero intertwiners preserves proportionality of intertwiners.
4. `GlobalTheory.SBUniform.exists_bound_period` — PROOF-READ (`EventuallyDeepSubset.lean:95-163`); any Schwartz--Bruhat function on matrices over a nonarchimedean local field vanishes outside an entrywise valuation lower bound $-N_0$ and is invariant under additive shifts of entrywise valuation $\ge M_0$.
5. `PositivityTheory.ThK.SplitLoc.integrable_zint` — PROOF-READ (`ExistsUpperProjectionInverseTranspose.lean:418-452`); $\abs{\det g'}_{\mathsf k}^{(a+a')/2-a'}$ bounded on compact support together with the $\GL_{a'}$-Haar Jacobian $\abs{\det g'}_{\mathsf k}^{-a'}$ yields $L^1(\GL_{a'}(\mathsf k),\mu_{a'})$ integrability for $a'<a$.
6. `PositivityTheory.ThK.SplitLoc.upperProjection_blockUpper_transpose` — PROOF-READ (`ExistsUpperProjectionInverseTranspose.lean:527-538`); direct block matrix multiplication $X_0\,\mathsf b^{\mathsf T}=A_{\mathsf b}^{\mathsf T}\,X_0$.
7. `PositivityTheory.ThK.SplitLoc.lowerProjection_blockUpper` — PROOF-READ (`ExistsUpperProjectionInverseTranspose.lean:539-550`); direct block matrix multiplication $Y_0\,\mathsf b=D_{\mathsf b}\,Y_0$.
8. `PositivityTheory.ThK.SplitLoc.exists_bump` — PROOF-READ (`ExistsUpperProjectionInverseTranspose.lean:454-492`); explicit indicator test functions on compact open congruence neighbourhoods around $X_0$ and $Y_0$ give non-zero values $p_{\mathrm{ram}}(\Phi_0)(1)>0$ and $p'_{\mathrm{ram}}(\Psi_0)(1)>0$.
9. `PositivityTheory.KCo.section_statement` — PROOF-READ (`PfDictSec.lean:123-151`; used in both `R06.L3` and `R08`); split-place idempotent embeddings of local $F_v$-matrices into $\A_E$ and basic norm/trace/congruence identities.
10. `PositivityTheory.KCo.action_uniqueness` — PROOF-READ (`PfActs.lean:58-166`); uniqueness of extending a smooth Weil representation on a split linear model by matrix actions on $U(V)(F_v)\times U(W)(F_v)$ (resp.\ $V'$).
11. `PositivityTheory.ThK.SplitAsm.split_character_facts` — PROOF-READ (`SplitCharacterFacts.lean:82-112`); extracting local smooth unitary components $\alpha_v,\beta_v$ with $\nu_v=\alpha_v/\beta_v$ ramified at $v\in T\subset P$.
12. `PositivityTheory.ThKF.exists_section` — PROOF-READ (`ExistsPureML.lean:12-22`; used in both `R08` and `R09`); existence of a $\C$-linear right-inverse section for a surjective linear map between complex vector spaces.
13. `PositivityTheory.KCo.so_statement` — PROOF-READ (`SoStatement.lean:191-200`); routine verification that conjugate-matrix transport under $\Weil'(\gamma)$ preserves full-rank support and Heisenberg eigenfunctions at $v_1$.
14. `PositivityTheory.ThKClose.Partner.Fam.sb` — PROOF-READ (`MatchEx.lean:37-40`); finite-place restricted product of local Schwartz--Bruhat functions agreeing almost everywhere with vacuum vectors is globally Schwartz--Bruhat.
15. `GlobalTheory.ThK.Dbl.Dense.posDef_cartan` — PROOF-READ (`DenseM.lean:39-71`); positive definiteness of $(X_0)_w\overline{\theta_w}$ from the Hermitian and Cartan-involution identities.
16. `PositivityTheory.ThKF.unimodularity_holds` — PROOF-READ (`Unimod.lean:102-109`); existence of a right-invariant Haar measure and measurable fundamental domain for $U(W)(F)\backslash U(W)(\A_F)$.
17. `PositivityTheory.ThKF.clsV` — PROOF-READ (`Kills0Of.lean:27-32`); packaging well-definedness, archimedean continuity, and $L^2(\mathcal F_W)$-integrability for $I$ from `P4.S1.R05`.
18. `PositivityTheory.ThKF.clsV'` — PROOF-READ (`Kills0Of.lean:33-44`); packaging well-definedness, sequential archimedean continuity, and $L^2(\mathcal F_W)$-integrability for $I'$ on $S_o$ from `P4.S1.R06`.
19. `PositivityTheory.ThKF.pure_soK` — PROOF-READ (`Kills0Of.lean:45-53`); varying the archimedean factor while holding $\varphi'_{v_1}\in\operatorname{span} S_{o,v_1}$ keeps the pure tensor inside $S_o$.
20. `PositivityTheory.ThKF.pureAct` — PROOF-READ (`TensOfEval.lean:106-119`); $\C$-linearity and $U(V')(F_{v_1})$-equivariance of pure-tensor insertion at $v_1$.

---

## Ledger entries

None. Every real mathematical argument in `res:P4.S6.R06.L1`--`L3` and `res:P4.S6.R06`--`R09` is reconstructed directly from `PROOF-READ` Lean files.

---

## Build check

Compiled with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S6_b.tex" --name P4_S6_b`:
- Status: `OK` (`pages=17`, well below the ~24-page planned budget and ~38-page ceiling; `pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S6_b\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull boxes `> 10pt`: `0` (`max 6pt`).
- Undefined references (expected for other sections not included in standalone compile): `39`.
