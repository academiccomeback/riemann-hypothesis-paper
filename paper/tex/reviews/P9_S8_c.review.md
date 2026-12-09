# Referee Review: `P9_S8_c` (`P9.S8.R06b`)

Reviewed files:
- `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_c.tex`
- `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_c.evidence.md`

Build check (pre-repair):
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_c.tex" --name P9_S8_c_ref` -> `OK P9_S8_c_ref pages=16`, `0` undefined references, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt` (`max 5pt`).

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `res:P9.S8.R06b.D1` | `ReciprocityTheory.ChartRestriction.G.Geo.Tor.Germ.FGLaw` | **EXACT** | All fields of `FGLaw`, `OAct`, `FB`, `ev`, `comp1`, `addOf` match Lean (`CocycleRightZeroThd.lean`). Minor notational gaps: `\mathbf{a}+_F\mathbf{b}` does not explicitly restate `\mathbf{b}` has zero constant terms (and uses bold reserved letters `\mathbf{a},\mathbf{b}`); juxtaposition `[\alpha]\mathbf{p}_0` for `[\alpha]\circ_1\mathbf{p}_0` is not introduced before use; `G=(F)` suggests a 1-tuple rather than structure with series tuple `F`; ring-involution axioms for `*` and ambient rings `\mathrm{PS}_{\mathcal{R}}(3,\mathsf{d})`/`(2,\mathsf{d})` in (iii)(d) are left implicit. |
| `res:P9.S8.R06b.D2` | `ReciprocityTheory.ChartRestriction.G.Geo.Tor.Germ.FB.IsCanonGauge` | **DEVIATION** | **Letter clash inside one statement**: line 90 defines `B=(G,A,\phi_1,\phi_2,\mathrm{sy},\mathrm{ad})` where `G` is the formal group law, and part (iv) lines 115–123 reuse `G` for an arbitrary series `G\in\mathcal{K}[[\mathbf{X},\mathbf{Y}]]` in `\nabla_{\mathsf{u},\varphi}^{\mathsf{m}}(G)` and `\nabla^{\mathsf{sgn},P}_{\xi,\mathsf{m}}(G)`. Also, parts (iv) and (v) omit quantifying `h\in\mathrm{PS}_{\mathcal{K}}(2,\mathsf{d})` (leaving `h` appearing bound to the canonical gauge of (i), whereas `nabla`, `ordNabla`, and `Hset` take arbitrary `h`), `\nabla_{\xi}^{\mathsf{m}}:=\nabla_{\mathsf{u},\varphi}^{\mathsf{m}}` is not defined before line 121, and `D_{\mathsf{u}}^{\mathbf{X}}` is given only verbally rather than by formula. |
| `res:P9.S8.R06b.D3` | `ReciprocityTheory.ChartRestriction.G.TB.IsRQ` | **EXACT** | All five definitions (`IsRQ`, `IntAA`, `WickVanishing.Nab.Ig`, `pairMin`, `OppositePairVanishing`) match Lean (`ConnectionKillsSeries.lean`, `IntegralFamilyPointZero.lean`, `GermSC.lean`). Minor: (ii) uses `G` for a power series (better `\mathsf{G}` to harmonize with `D2`). |
| `res:P9.S8.R06b.L1` | `PI.DivPowInteg` | **EXACT** | Matches `PI.DivPowInteg` (`DivPowInteg.lean`) completely, including the `\operatorname{supp}(P_0)` hypothesis before base change. Minor: `L^0 := \mathcal{R}\cdot 1_{\mathcal{K}}` is left to the proof, and `\alpha_{\mathrm{L}},\beta_{\mathrm{R}}` in `\mathsf{m}(\alpha_{\mathrm{L}}),\mathsf{m}(\beta_{\mathrm{R}})` are not explicitly tied to `I \sqcup J` before use in (ii). |
| `res:P9.S8.R06b.L2` | `PI.WickFormula` | **EXACT** | Matches `PI.WickFormula` (`WickFormula.lean`) completely. Minor: should note `\mathcal{A}` is associative unital (not assumed commutative), define commutator `[x,y]:=xy-yx`, specify increasing index order in `ordEval`, and explain `\alpha_{\mathrm{L}},\beta_{\mathrm{R}}` on `\{1,\dots,\mathsf{r}\}\sqcup\{1,\dots,\mathsf{s}\}`. |
| `res:P9.S8.R06b.L3` | `ReciprocityTheory.ChartRestriction.G.TB.WickVanishing.Nab.invariantDerivations_commute_formal_connection` | **EXACT** | Parts (i)–(iii) match `DofCommSt`, `ConnectionCommutator`, and `ConnectionKillsSeries` (`GaugeExp.lean`, `ConnectionKillsSeries.lean`) for arbitrary `h\in\mathrm{PS}_{\mathcal{K}}(2,\mathsf{d})`. Minor: uses `G` in (ii) for the target series (better `\mathsf{G}` to avoid confusion with formal group law `G`). |
| `res:P9.S8.R06b.L4` | `ReciprocityTheory.ChartRestriction.G.TB.WickVanishing.Nab.rel_hL` | **EXACT** | Parts (i) and (ii) match `dof_sig` (`ConstantCoeffAddFirstSecond.lean`) and `rel_hL` (`SigCancel.lean`) without `IsRQ`. |
| `res:P9.S8.R06b.L5` | `ReciprocityTheory.ChartRestriction.G.TB.WickVanishing.Nab.connection_first_identity` | **DEVIATION** | First Lean root `connection_first_identity` has type `ConnectionIntegrality` (`ConnectionKillsSeries.lean:77-83`), which includes the hypothesis `IsRQ (R := R) k`, whereas `L5` omits `IsRQ`. The second Lean root `exp_conj_connection_integral` (`ExpConjConnectionIntegral.lean:40-45`) proves the exact `IsRQ`-free statement printed in `L5` (with `u',\varphi'\in\mathcal{R}^{\mathsf{d}}`, equivalent to `\xi\in H_{\mathcal{R}}(h)`). Fix: make `exp_conj_connection_integral` the first Lean root on `L5`'s `\Lean` line (keeping `connection_first_identity` second), and change `G` to `\mathsf{G}`. |
| `res:P9.S8.R06b.L6` | `ReciprocityTheory.ChartRestriction.G.TB.SCPf.ordNabla_wick` | **DEVIATION** | Two issues: (1) reuses reserved letters `a, b` (violating C.1/W6 and line 4's explicit reservation) in `\xi_a, \xi_b` (and `A_a^\pm, B_b^\pm` in the proof); (2) uses `\operatorname{ordEval}(A_a^+,A_a^-;(\mathsf{n}!)^{-1}\Delta_{\tilde{\kappa}_W}^{\mathsf{n}}(\tilde{P}))` in the statement when `L2` only defined `\operatorname{ordEval}` on `\{1,\dots,\mathsf{r}\}` and `\{1,\dots,\mathsf{s}\}`, without fixing the bijection `\mathcal{I}^+ \simeq \{1,\dots,\mathsf{r}\}`, `\mathcal{I}^- \simeq \{1,\dots,\mathsf{s}\}` until inside the proof (line 418). Also note `ordNabla_wick` writes `\widetilde{\delta_{\kappa_W}^{\mathsf{n}}(P)}` on the RHS, equal to `\Delta_{\tilde{\kappa}_W}^{\mathsf{n}}(\tilde{P})` via `delta_pow_rename`. |
| `res:P9.S8.R06b` | `ReciprocityTheory.ChartRestriction.G.TB.WickVanishing.Closed.symmetric_canonical_gauge` | **EXACT** | Matches `SCSt` (`GermSC.lean:29-41`) verbatim, including `IsRQ` and `J\subseteq\mathcal{K}` an `\mathcal{R}`-submodule with `1\in J`. Minor: clarify `\lambda\mapsto(0,\psi(\lambda))` and `\lambda\mapsto\xi_h(\lambda)+(0,\psi(\lambda))`. |

---

## COMPLETENESS & RULES W1–W12

- **Completeness & file order**: All 1 unit of `results_part9.jsonl` in this chunk (`P9.S8.R06b`) plus its preparatory definitions `D1`–`D3` and split lemmas `L1`–`L6` are present in valid dependency order, labelled `res:P9.S8.R06b*`, with `\Origin{F}` and `\Lean{...}` lines.
- **Ledger**: No `Ledger` remarks exist; all real arguments of `P9.S8.R06b` (the full `dom=122` cone plus `PI.DivPowInteg` and `PI.WickFormula`) are reconstructed in full.
- **Lean-name audit**: All 10 `\Lean{...}` blocks (64 root mentions) and all 62 `\LeanRef{...}` declarations were checked via `rhq.py sig` and verified in the Lean source files. However, two rule violations were found:
  1. Line 310 (`L4` proof): `\mathrm{ig\_dlog}` is a Lean identifier appearing in running prose (violates W7 / C.1.9).
  2. Line 238 (`L2` proof): `(\LeanRef{PI.WickFormula.Asm.claim})` is placed as a routine-verification pointer right after the statement of the main induction claim; `Asm.claim` is NOT a routine verification (it is the whole inductive step of `L2`, already listed on `L2`'s `\Lean` line and proved in full in the immediately following lines).
- **W6 / C.1 reserved letters**: Line 4 explicitly reserves `x, \eps, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j`, yet `\mathbf{a},\mathbf{b}` appear in Conventions (lines 9, 14) and `\xi_a,\xi_b, A_a^\pm, B_b^\pm` appear in `L6` and `R06b`.
- **W10 style**: No em dashes (`---`), no footnotes, consistent British spelling (`normalisation`, `specialise`, `linearise`-free).

---

## PER-UNIT VERDICTS & EXACT FIXES

### Conventions (`lines 3–15`)
- **Verdict**: **minor**
- **Lean evidence**: `CocycleRightZeroThd.lean:11-24`, `HasSubstEv.lean:13-34` (PROOF-READ).
- **Fix**: Replace `\mathbf{a},\mathbf{b}` with `\boldsymbol{\mathsf{a}},\boldsymbol{\mathsf{b}}` (avoiding reserved letters `a,b`) and explicitly require both `\boldsymbol{\mathsf{a}},\boldsymbol{\mathsf{b}} \in \mathrm{Pt}_{\mathcal{R}}(\nu,\mathsf{d})` to have zero constant terms in `\boldsymbol{\mathsf{a}}+_F\boldsymbol{\mathsf{b}}`.

### `res:P9.S8.R06b.D1`
- **Verdict**: **minor**
- **Lean evidence**: `CocycleRightZeroThd.lean:57-159` (PROOF-READ).
- **Fix**:
  1. In (ii), add "(and write `[\alpha]\mathbf{a}` for `[\alpha]\circ_1\mathbf{a}`)" so juxtaposition in (iii)(d) and `D2`(i) is defined.
  2. In (iii), replace "commutative formal group law `G=(F)`" with "commutative formal group law `G` with series tuple `F`", specify ring-involution axioms for `*`, and state the ambient rings `\mathrm{PS}_{\mathcal{R}}(3,\mathsf{d})` (first two laws) and `\mathrm{PS}_{\mathcal{R}}(2,\mathsf{d})` (last four laws) in (iii)(d).

### `res:P9.S8.R06b.D2`
- **Verdict**: **major**
- **Lean evidence**: `CocycleRightZeroThd.lean:26-28, 160-191`; `ConnectionKillsSeries.lean:11-44`; `GermSC.lean:14-21` (PROOF-READ).
- **Fix**:
  1. Resolve the letter clash inside `D2`: rename the argument power series `G \in \mathcal{K}[[\mathbf{X},\mathbf{Y}]]` in (iv) to `\mathsf{G} \in \mathcal{K}[[\mathbf{X},\mathbf{Y}]]` (and likewise in `D3`(ii), `L3`(ii), `L5`, `R06b`, keeping `G` exclusively for the formal group law).
  2. In (iv) and (v), explicitly quantify `h \in \mathrm{PS}_{\mathcal{K}}(2,\mathsf{d})` (arbitrary, not necessarily a canonical gauge) and define `\nabla_\xi^{\mathsf{m}} := \nabla_{\mathsf{u},\varphi}^{\mathsf{m}}` before using it in `\nabla_{\xi,\mathsf{m}}^{\mathsf{sgn},P}`.
  3. Write out the explicit formula `D_{\mathsf{u}}^{\mathbf{X}}(\mathsf{G}) := \sum_{\gamma=1}^{\mathsf{d}} \mathrm{lift}_X\bigl(\sum_{\delta=1}^{\mathsf{d}}\mathsf{u}_\delta(\partial_{1,\delta}F_\gamma^{\mathcal{K}})(\mathbf{p}_0,0)\bigr)\partial_{X_\gamma}\mathsf{G}` in (ii).

### `res:P9.S8.R06b.D3`
- **Verdict**: **minor**
- **Lean evidence**: `ConnectionKillsSeries.lean:50-53`; `IntegralFamilyPointZero.lean:17, 73-83`; `GermSC.lean:22-28` (PROOF-READ).
- **Fix**: Replace `G` by `\mathsf{G}` in (ii) to harmonize with `D2`.

### `res:P9.S8.R06b.L1`
- **Verdict**: **minor**
- **Lean evidence**: `DivPowInteg.lean:9-23`; `.../DiscriminantTheorems/DivPowInteg.lean:7-9`; `GenDefs.lean:10-49`; `GenPow.lean:10-158`; `GenVan.lean:10-110`; `NatMulFactorialBound.lean:16-153` (PROOF-READ).
- **Fix**:
  1. In (i), specify `L^0 := \mathcal{R}\cdot 1_{\mathcal{K}}`.
  2. Define `\alpha_{\mathrm{L}}, \beta_{\mathrm{R}} \in I \sqcup J` for the variable indices of `T_{\mathrm{L},\alpha}, T_{\mathrm{R},\beta}` before using `\mathsf{m}(\alpha_{\mathrm{L}}), \mathsf{m}(\beta_{\mathrm{R}})` in (ii).
  3. In the proof of (ii), note `\operatorname{supp}(P)\subseteq\operatorname{supp}(P_0)` (so `P\in\operatorname{Low}_{\mathrm{L}}(\mathsf{n})`), and cite `\LeanRef{PI.DivPowInteg.Gen.pderiv_mem_lowDeg}` for preservation under `\partial_{T_{\mathrm{R},\beta}}` alongside `pderiv_mem_lowDeg_of_succ`.

### `res:P9.S8.R06b.L2`
- **Verdict**: **major**
- **Lean evidence**: `WickFormula.lean:9-35`; `.../DiscriminantTheorems/WickFormula.lean:8-11`; `DeltaEqGdelta.lean:8-39`; `OrdEvalEqSumOf.lean:10-98`; `LprodAddSmul.lean:10-179`; `GenPow.lean:10-95`; `GenVan.lean:10-103`; `XdegLeTotalDegree.lean:7-211` (PROOF-READ).
- **Fix**:
  1. Statement: clarify that `\mathcal{A}` is an associative unital `\mathcal{K}`-algebra (not necessarily commutative), `[x,y]:=xy-yx`, the products in `ordEval` are taken in increasing order `1,\dots,\mathsf{r}` and `1,\dots,\mathsf{s}`, and `\alpha_{\mathrm{L}},\beta_{\mathrm{R}}` denote the two summands of `\{1,\dots,\mathsf{r}\}\sqcup\{1,\dots,\mathsf{s}\}`.
  2. Proof (major fix, line 234): fix the off-by-one summation range! Separating the `\mathsf{n}=0` term `\operatorname{ordEval}(\boldsymbol{\mathsf{a}},\boldsymbol{\mathsf{a}}'; T_{\mathrm{L},\alpha}Q)\cdot\sigma_0 = \mathsf{a}_\alpha\cdot\operatorname{ordEval}(\boldsymbol{\mathsf{a}},\boldsymbol{\mathsf{a}}'; Q)\cdot\sigma_0` and summing the `(\mathsf{n}+1)` recurrence over `0 \le \mathsf{n} \le N-1` (empty when `N=0`) yields `\psi_{N+1}(T_{\mathrm{L},\alpha}Q) = \mathsf{a}_\alpha\cdot\psi_{N+1}(Q) + \psi_N(\mathrm{d}_{\mathrm{L},\alpha}(Q))`.
  3. Proof (major fix, line 238): remove the improper routine-verification tag `(\LeanRef{PI.WickFormula.Asm.claim})` (and delete it from `DELEGATED TO THE FORMALIZATION` in `.evidence.md`), as `Asm.claim` is the main inductive argument itself (already on `L2`'s `\Lean` line and proved in full immediately after); also write `N = N' + 1` (with `N' > \mathsf{d}_0`) explicitly before using `N'`.

### `res:P9.S8.R06b.L3`
- **Verdict**: **minor**
- **Lean evidence**: `DofComm.lean:18-309`; `LogInv.lean:59-184`; `LogChain.lean:156-165`; `ConnectionSecondOfCommute.lean:24-51`; `ConnectionKillsSeries.lean:16-120` (PROOF-READ).
- **Fix**: Replace `G` with `\mathsf{G}` in (ii) and its proof; on line 263, write `\operatorname{const}(J_{\zeta,\delta})=\delta_{\zeta,\delta}` to match the indices on line 266.

### `res:P9.S8.R06b.L4`
- **Verdict**: **major**
- **Lean evidence**: `IntegralFamilyPointZero.lean:17-124`; `ConstantCoeffAddFirstSecond.lean:48-130`; `FirstDerivativeShiftIntegral.lean:14-201`; `IntegralFamilyFirstZeroSecond.lean:55-142`; `CoeffActAdd.lean:26-125`; `SigCancel.lean:34-201` (PROOF-READ).
- **Fix**:
  1. Line 310 (major fix): replace the Lean identifier `\mathrm{ig\_dlog}` in running prose with "the logarithmic-derivative integrality property above".
  2. Line 337 (major fix): in item (4), replace `(using F^{\mathcal{K}}(0,\mathbf{p}_1)=\mathbf{p}_1)` with `(using F^{\mathcal{K}}(\mathbf{p}_1,0)=\mathbf{p}_1, which follows from F^{\mathcal{K}}(0,\mathbf{p}_1)=\mathbf{p}_1 and commutativity)`.
  3. Lines 308 and 360–368 (minor): note explicitly that axis normalisation gives `\operatorname{const}(\phi_1)=\operatorname{const}(\phi_2)=\operatorname{const}(\mathrm{sy})=\operatorname{const}(\mathrm{ad}_{\omega_0})=1`, and that `\mathrm{d}[\omega_0]_{\gamma,\delta}` lies in the image of `\mathcal{R}\to\mathcal{K}`.

### `res:P9.S8.R06b.L5`
- **Verdict**: **major**
- **Lean evidence**: `ExpConjConnectionIntegral.lean:40-90`; `ConnectionKillsSeries.lean:77-83` (PROOF-READ).
- **Fix**:
  1. Statement deviation fix: reorder `L5`'s `\Lean` line so `ReciprocityTheory.ChartRestriction.G.TB.WickVanishing.Nab.exp_conj_connection_integral` is first (exact match without `IsRQ`) and `connection_first_identity` is second.
  2. Replace `G` with `\mathsf{G}` to harmonize with `D2`(iv).

### `res:P9.S8.R06b.L6`
- **Verdict**: **major**
- **Lean evidence**: `SCWick.lean:22-84`; `LiftXHasSubst.lean:41-200`; `SecondOrderIterateEqZero.lean:13-143` (PROOF-READ).
- **Fix**:
  1. Replace reserved subscripts `a, b` in `\xi_a,\xi_b, A_a^\pm, B_b^\pm` with `\xi_{\mathsf{a}}, \xi_{\mathsf{b}}, A_{\mathsf{a}}^\pm, B_{\mathsf{b}}^\pm`.
  2. In the statement, fix the indexing bijections `\mathcal{I}^+ \simeq \{1,\dots,\mathsf{r}\}` and `\mathcal{I}^- \simeq \{1,\dots,\mathsf{s}\}` matching the fixed enumeration of `\mathcal{I}` in `D2`(iv), so `\operatorname{ordEval}` and `\Delta_{\tilde{\kappa}_W}` match `L1` and `L2`.
  3. In the proof, note `\nabla_{\mathsf{u},\varphi}^{\mathsf{m}} \in \End_{\mathcal{K}}(\mathcal{K}[[\mathbf{X},\mathbf{Y}]])` (`\LeanRef{ReciprocityTheory.ChartRestriction.G.TB.SCPf.nablaL}`), and clarify that `\LeanRef{...delta_pow_rename}` identifies `\Delta_{\tilde{\kappa}_W}^{\mathsf{n}}(\tilde{P})` with the renaming of `\delta_{\kappa_W}^{\mathsf{n}}(P)` (matching the Lean statement of `ordNabla_wick` and used in `P9.S8.R06b`).

### `res:P9.S8.R06b`
- **Verdict**: **minor**
- **Lean evidence**: `GermSC.lean:29-41`; `Closed.lean:25-26`; `SCMain.lean:15-84`; `LiftXEqRename.lean:16-101` (PROOF-READ).
- **Fix**:
  1. In statement, clarify `(0,\psi)` means `\lambda\mapsto(0,\psi(\lambda))` and `\xi_h+(0,\psi)` means `\lambda\mapsto\xi_h(\lambda)+(0,\psi(\lambda))`, and use `J^0:=\mathcal{R}\cdot 1_{\mathcal{K}}` (as in `L1`).
  2. In proof, replace `\xi_a,\xi_b` with `\xi_{\mathsf{a}},\xi_{\mathsf{b}}`, replace `G` with `\mathsf{G}`, and explicitly cite `\cref{res:P9.S8.R06b.L6}` compatibility (`delta_pow_rename`) when deducing `\Delta_{\tilde{\kappa}_W}^{\mathsf{n}}(\tilde{P})=0` from `\delta_{\kappa_W}^{\mathsf{n}}(P)=0`.

---

## Summary Tallies (BEFORE Repair)
- **Blockers found**: `0`
- **Majors found**: `5` (`D2`, `L2`, `L4`, `L5`, `L6`)
- **Wrong / deviating statements**: `3` deviating (`D2`, `L5`, `L6`), `0` wrong
- **Minor units**: `5` (`Conventions` + `D1`, `D3`, `L1`, `L3`, `R06b`)
