# Referee Review of `P4_S7_e.tex` (Chunk `P4_S7_e`: `P4.S7.R19` and `P4.S7.R19.L1`)

Chunk 5 of 5 of Part IV, Section 7 ("Theorem K: the base case and the induction on Witt indices").
Target files reviewed:
- [P4_S7_e.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S7_e.tex)
- [P4_S7_e.evidence.md](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S7_e.evidence.md)

---

## STATEMENT AUDIT

| Result ID | First Lean root | Verdict | What differed |
|---|---|---|---|
| `res:P4.S7.R19.L1` | `GlobalTheory.ThK.AnAll` | `EXACT` | None. Quantifiers, `G.q = 0`, `IsMatched`, `PolConst`, `PolMatch`, and conclusion `G.M.I om Φ h = c * G.M'.I om' Φ' h` match `AnAll` (`CTSmallCone.lean:294-298`) exactly, and `IsMatched` forces goodness of `B`, `G`, `X` (including `IsCMExt`, `IsStd`, `Unramified`, and convergence of `I'` on `schA` at `q=0`). |
| `res:P4.S7.R19` | `PositivityTheory.ThKG.Leaves.kBeta` | `DEVIATION` | Three non-mathematical/quantifier deviations from `StepBeta`, `StepAlpha`, and `ThetaIntegralsAgree` (`WeilTensorModels.lean:559-592`): (1) lines 47--48 place `Assume $B$, $G$, and $G_1$ are good` and `let $R,R_1$ be archimedean matching maps` as outer hypotheses (and before parts (a) and (b) fix their dimensions), whereas Lean quantifies over arbitrary `B`, `G`, `G₁`, and raw `RealMaps` triples `R`, `R₁` (vacuously true with $C=1$ whenever $B,G,G_1$ are not good or no local matchings exist, while goodness is what yields the rank bounds $a>b+2$, $a+b$ even, $(a-b-2)/2 \ge 4$ and $b+2>a'$, $b+a'$ even, $(b+2-a')/2 \ge 4$); (2) lines 49 and 53 quantify over "the matching constants $c,c_1\in\C^\times$ of \cref{res:P4.S7.R18}" whereas Lean quantifies over all $c,c_1\in\C$ satisfying `IsConst` (equivalent via `OneConst` in \cref{res:P4.S7.R18}, which shows such constants exist uniquely and are non-zero); (3) part (b) omits the independence parenthetical for $C$ and the \cref{res:P4.S1.R02} citation for $H,H'$. |

---

## Pre-Repair Tallies

- **Blockers**: `0`
- **Majors**: `1` (`res:P4.S7.R19.L1`: `$I, I'$` symbol clash in the proof)
- **Wrong statements**: `0` (`1` deviating statement: `res:P4.S7.R19`, outer quantifier/goodness phrasing)
- **Minor issues**: `9` across `res:P4.S7.R19.L1`, the step-factor exposition block, and `res:P4.S7.R19` (listed below)

---

## Unit-by-Unit Audit

### 1. Helper Lemma `res:P4.S7.R19.L1` (Extending the matching identity when $q=0$)
- **Verdict**: **major** (proof symbol clash), with **minor** exposition/dependency issues.
- **Lean evidence**:
  - Statement verified against `GlobalTheory.ThK.AnAll` (`CTSmallCone.lean:294-298`, PROOF-READ).
  - Proof verified line by line against `PositivityTheory.ThKF.anAll_of` (`ExistsEnlarge.lean:67-118`, PROOF-READ), `kill_aug` (`ExistsEnlarge.lean:43-66`, PROOF-READ), `exists_enlarge` (`ExistsEnlarge.lean:12-39`, PROOF-READ), `pure_mem_So`, `so_le`, `good_std` (`Factor.lean:62-99`, PROOF-READ), `pure_mem_schA` (`EqOfComponentTensorAdelicFunctionEq.lean:43-51`, PROOF-READ), `GlobalTheory.PureFactor.exists_rest_factor` (`ExistsFactorPureTensorComponentAtPlace.lean:89-118`, PROOF-READ), `PositivityTheory.ThKF.pureAct` (`TensOfEval.lean:106-119`, PROOF-READ; `PureAct` at `CartanConj.lean:116-124`, STATEMENT-READ), `iLeft`, `I_left`, `L2.integral_right`, `unimodularity_holds` (all PROOF-READ).
  - All six `\LeanRef{...}` declarations in the proof exist via `rhq.py sig` and are genuinely routine verifications of kind (c).
- **Findings**:
  1. **Major — Symbol clash `$I, I'$`**: Line 10 introduces `finite index sets $I,I'$` ($i\in I$, $i'\in I'$) while `$I, I'$` simultaneously denote the theta integrals $I(\Phi)$ and $I'(\Phi')$ throughout the lemma and proof (lines 6, 20, 24, 26).
  2. **Minor — Potentially circular citation**: Line 22 cites `(\cref{res:P4.S6.R08}~(a) or \cref{res:P4.S7.R18}~(c))`. In Lean, `anAll_of` depends on `KCoinv` (`P4.S6.R08`~(a)), whereas `P4.S7.R18` (`kConst` via `const_of` and `keyA`) uses `AnAll`. Citing `P4.S7.R18`~(c) inside `P4.S7.R19.L1` should be removed.
  3. **Minor — `SoLoc` is a set, not defined as a subspace**: Line 22 refers to `the local full-rank-support subspace $S_{o,v_1}$`. In Lean (`WeilTensorModels.lean:275-276`), `Model.SoLoc` is defined as a `Set`, and `pure_mem_So` takes membership in `Submodule.span ℂ (M'.SoLoc ...)`. Calling $S_{o,v_1}$ a "subset" is exact.
  4. **Minor — Omitted argument `(h)` and $\rho_{i'}$ clarification**: Lines 24 and 26 write `I(\Phi)=c\,I'(\Phi'_0)`, `I'(\Phi'_0)=I'(\Phi')`, and `I(\Phi)=c\,I'(\Phi')` without `(h)`, and line 26 writes `\rho_{i'}(y^{v_1})` without explaining that $y_{v_1}$ is the $v_1$-component of $y$ and $\rho_{i'}$ is a function on $(V'\otimes W)(\A_F)$ depending only on the components away from $v_1$ (matching `exists_rest_factor`), and that $A_{v_1}(\Weil')$ is spanned by $\varphi_1-\varphi$ for $\varphi,\varphi_1\in\mathcal S((V'\otimes W)(F_{v_1}))$ related by the local $U(V')(F_{v_1})$-action (`augAt`).

### 2. Prose Block "Step factors and partial Hecke $L$-functions" (lines 29--43)
- **Lean evidence**: Verified against `stepFac`, `idealVal`, `chrW`, `eps`, `gauss`, `condExp`, `unifAt` (`WeilTensorModels.lean:111-133, 552-556`), `charL`, `charFam`, `locChar`, `val`, `UnrAt` (`NotIsSplitOfIsInertAt.lean:23-25, 352-370`), `eulerProd`, `locL` (`NormEulerPolySubOneLe.lean:16-114, 344-352`), `CondLE`, `unitCong`, `Res` (`RankEqCard...lean:44-60, 562`), `unif`, `atFin` (`IsUnitaryNormOf.lean:23-53`), and `stepFac_eq` (`StepFacEq.lean:36-43`).
- **Findings (all minor)**:
  1. Line 35 uses $v_w(\mathfrak a)$ while $v$ denotes a place of $F$; use $\operatorname{ord}_w(\mathfrak a)$ (matching `P4_S7_c.tex`). Also note that $F_v\to E_{w_v}$ (`complMap`) is the canonical embedding, which is an isomorphism when $B$ is good.
  2. Line 39 states `least $c\ge 0$ with $\nu_v$ trivial on $1+\varpi_v^c\cO_{F_v}$`, which is imprecise at $c=0$ since $1+\varpi_v^0\cO_{F_v}=\cO_{F_v}\not\subseteq F_v^\times$; Lean's `CondLE` tests $\cO_{F_v}^\times\cap(1+\varpi_v^c\cO_{F_v})$ (which equals $1+\varpi_v^c\cO_{F_v}$ for $c\ge 1$, in particular for ramified $\nu_v$ at $v\in P\cap T_X$ when $X$ is good).
  3. Line 43 writes `$w\nmid S_0$` and `\text{unr.}`; write `$w$ not above $S_0$` and `unramified` for clarity and style rule W10.

### 3. Theorem `res:P4.S7.R19` (Step formulas along hyperbolic planes)
- **Verdict**: **minor** (statement deviation + minor proof/spelling issues).
- **Lean evidence**:
  - Statement verified against `StepBeta`, `StepAlpha`, `ThetaIntegralsAgree` (`WeilTensorModels.lean:559-592`, READ IN FULL), `Geo.IsGood`, `Chars.IsGood`, `IsTriple`, `IsConst`, `Plane.IsAdapted` (`WeilTensorModels.lean:350-549`, READ IN FULL).
  - Proof verified line by line against `PositivityTheory.ThKG.Leaves.kBeta` and `kAlpha` (`CtSmallCone.lean:200-232`, PROOF-READ), `KeyB`, `keyB_of`, `RelA`, `KeyA`, `keyA_of` (`KeyAOf.lean:23-127`, PROOF-READ), `Below`, `Claim` (`PolDense.lean:22-31`, DEFINITION-READ), `polConst_of`, `isConst_of`, `claim_of`, `below` (`CtSmallCone.lean:154-199`, PROOF-READ), `polMatch_mem`, `split2_smul` (`PureEqPureA.lean:99-118`, PROOF-READ), `PositivityTheory.ThK.Close.facNe` (`ExistsUnitChrWNe.lean:40-51`, PROOF-READ), `GlobalTheory.ThK.agree_of_parts` (`MatchingOfParts.lean:36-38`, PROOF-READ), and `PositivityTheory.ThKG.agree_of_leaves` (`AgreeOfLeaves.lean:7-8`, PROOF-READ).
  - Both `\LeanRef{...}` declarations (`polMatch_mem`, `split2_smul`) exist via `rhq.py sig` and are genuinely routine verifications of kind (c).
- **Findings**:
  1. **Statement deviation (minor)**: Restructure lines 47--56 so that `G, G_1, R, R_1` are introduced inside parts (a) and (b) with their exact rank types (`R, R_1` as archimedean map data of the form in \cref{res:P4.S6.R04}, without presupposing `IsRealMaps`); do not restrict the outer theorem to good `B, G, G_1` (state explicitly that if no compatible locally matched data exist for both $G$ and $G_1$—in particular if any of $B, G, G_1$ fails to be good—the matching assertion holds vacuously with $C=1$, while under goodness of $B$ and $G$ the rank inequalities hold); and quantify over all $c,c_1\in\C$ satisfying $I(\Phi)=c\,I'(\Phi')$ and $I_1(\Phi_1)=c_1\,I'_1(\Phi'_1)$ on all matched pairs (noting that by \cref{res:P4.S7.R18} they exist uniquely and lie in $\C^\times$). Add the independence parenthetical for $C$ and the \cref{res:P4.S1.R02} citation in (b).
  2. **Minor — Justifying `Below(p+q)` (`Claim`) from \cref{res:P4.S7.R18}**: Line 62 asserts that by \cref{res:P4.S7.R18}, the inductive claim (`Below`) holds unconditionally at every locally matched triple. Since \cref{res:P4.S7.R18}~(b) as stated may only assert `OneConst` (existence of $\Phi'_0\in S_o$ with $I'_1(\Phi'_0)\ne 0$ and unique non-zero $c_1$) while `Claim` (proved inside \cref{res:P4.S7.R18}'s induction) requires non-vanishing on $\mathrm{PolData}(M_1)$ and $\mathrm{PolData}(M'_1)\cap S_o$ (used by `KeyB` and `KeyA` in \cref{res:P4.S7.R11}), add the short derivation from \cref{res:P4.S7.R18}~(b) using archimedean Fock density (\cref{res:P4.S6.R08}~(c)), continuity of $I'_1$ on $S_o$ (\cref{res:P4.S1.R06}), \LeanRef{PositivityTheory.ThKF.pure\_mem\_So}, and \cref{res:P4.S6.R08}~(b). Also add `\LeanRef{PositivityTheory.ThKG.Leaves.polConst\_of}` at line 66.
  3. **Minor — US spelling**: Lines 74 and 80 write `Canceling` / `canceling`; change to British `Cancelling` / `cancelling` (rule W10).

---

## Exact Fixes Applied

1. In `res:P4.S7.R19.L1`: renamed index sets $I,I'$ to $\mathcal J,\mathcal J'$; removed `\cref{res:P4.S7.R18}~(c)` from line 22; changed `subspace $S_{o,v_1}$` to `subset $S_{o,v_1}$`; added `(h)` to global $I,I'$ equations and clarified $\rho_{i'}$ and $A_{v_1}(\Weil')$.
2. In the step-factor preamble: replaced $v_w(\mathfrak a)$ by $\operatorname{ord}_w(\mathfrak a)$, clarified $F_v\to E_{w_v}$, fixed the conductor condition to $\cO_{F_v}^\times\cap(1+\varpi_v^c\cO_{F_v})$, and expanded `$w\nmid S_0$` / `unr.` to `$w$ not above $S_0$` / `unramified`.
3. In `res:P4.S7.R19`: aligned outer quantifiers, goodness/vacuity, `RealMaps` data, and `IsConst` quantification with Lean's `StepBeta` and `StepAlpha`; added the missing parenthetical and citation in (b); justified `Below` (`Claim`) directly from \cref{res:P4.S7.R18}~(b) and \cref{res:P4.S6.R08}~(b)--(c); and fixed `Cancelling`/`cancelling` spelling.

---

## Build Check

- Pre-repair build (`--name P4_S7_e_ref`): `OK`, `pages=5`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`, `undefined references (expected for other sections): 44`.
- Post-repair build (`--name P4_S7_e`): verified after final edit (recorded in [P4_S7_e.evidence.md](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S7_e.evidence.md)).
