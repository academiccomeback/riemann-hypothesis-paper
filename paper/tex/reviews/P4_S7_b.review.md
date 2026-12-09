# Referee Report: `P4_S7_b` (`P4.S7.R17.L1`--`L6`, `P4.S7.R17`, `P4.S7.R04`, `P4.S7.R05`, `P4.S7.R06`, `P4.S7.R03`, `P4.S7.R03.discharge`)

Reviewed files:
- Body LaTeX: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_b.tex` (before repair, 373 lines)
- Evidence: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_b.evidence.md`
- Source of truth: Lean 4 archive (`E:/Riemann Hypothesis/lean-archive/lean/src/`) and SQLite declaration index (`E:/Riemann Hypothesis/analysis/index/decls.sqlite`).

Pre-repair build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_b.tex" --name P4_S7_b_ref`):
`OK  P4_S7_b_ref  pages=21`, undefined control sequences: `0`, multiply defined labels: `0`, overfull boxes `> 10pt`: `0`, expected external undefined references: `87`. All `104` `\Lean{...}` declarations and `74` (`65` unique) `\LeanRef{...}` declarations exist in `decls.sqlite` (`Missing: []`).

Summary tallies BEFORE repair:
- **Blockers**: `0`
- **Majors**: `5` (`P4.S7.R17.L2`, `P4.S7.R17.L3`, `P4.S7.R17.L4`, `P4.S7.R17.L5`, `P4.S7.R17.L6`)
- **Wrong statements**: `2` (`P4.S7.R17.L2`, `P4.S7.R17.L4`)
- **Deviating statements**: `3` (`P4.S7.R17.L3`, `P4.S7.R17.L5`, `P4.S7.R17.L6`)
- **Minor issues**: `6` (reserved-letter clashes in `L1`, `R17`, `R04`, `R06`, `R03`, plus proof typos `(\mathsf p)\notin w_\tau^2` and `g_1^{\mathsf T}` vs `g_1=g_0^{\mathsf T}` in `R03`, `F(u)` field-letter clash in `R03`, `\phi_W` vs `\varphi_W` in `R05`, and missing `\Lean` line on `R03.discharge`)

---

## STATEMENT AUDIT

| Unit (`res:...`) | First `\Lean` root (pre-repair) | Verdict | What differed |
|---|---|---|---|
| `P4.S7.R17.L1` | `GlobalTheory.ThK.Dbl.Stab2Cpt` | **EXACT** | Statement matches `Stab2Cpt`, `HgtEx`, `HgtInt` (`ContinuousFlat.lean:14-16`, `PairsStable.lean:60-79`). Minor improvements: clarify in `(c)` that integrability holds for *any* height `\mathsf a` relative to `K` and diagonal `\iota_Y`, and rename reserved dummy symbols `k, t, t_0` -> `\varkappa, \tau, \tau_0` (noting `\mathsf a>0` precludes any `0^{neg}` totality convention). |
| `P4.S7.R17.L2` | `GlobalTheory.ThK.Dbl.DblW` | **WRONG** | **(1) Wrong equality in `(c)` (`SWFull`, `PairsStable.lean:51-59`)**: TeX states `\hat E` matches `"\mathsf a^{s-s_0}\varphi_W"` on `\{\re s>\tau_0\}` instead of matching the **Siegel Eisenstein series** `E(\cdot,s;\varphi_W)=\sum_{\gamma\in P_W(F)\backslash G_2(W)(F)}\mathsf a(\gamma\cdot)^{s-s_0}\varphi_W(\gamma\cdot)` (`IsEisCont.half`); it also uses `\tau_0` without `\exists\tau_0\in\R`. **(2) Minor precision gaps in `(a)`/`(c)`**: clarify `\ell_W,\ell_X` scaling constants `c'_{\nu,W},c'_{\nu,X}>0` per additive Haar measure `\nu`, write the transposed `DblX` right-hand sides (`BoxSecX.lean:21-23`) explicitly, and note `0<\mu_M(D_M),\mu_W(D_W)<\infty` so the set average `⨍` has no division-by-zero issue. |
| `P4.S7.R17.L3` | `GlobalTheory.ThK.Dbl.kpair_cont` | **DEVIATION** | **(1) Unbound parameter**: `s_1` appears free in `\mathsf a^{s-s_1}\varphi` in `(a)` without quantification (`\forall s_1\in\C`). **(2) Hypothesis mismatch / implicit definition**: citing `\cref{res:P4.S2.R06}~(ii)` for `(U,\hat E)` implicitly drags in `\chi|_{\A_F^\times}=\eta_{E/F}^c`, whereas `kpair_cont` (`ContinuousFlat.lean:49-56`) works for any definite `Y` of rank `\mathsf m\ge 1` (not only `Y\in\{X,W\}`), any unitary Hecke `\chi`, and an `IsEisCont` family (`U\subset\C` open connected, `\hat E` jointly continuous and holomorphic in `s`, matching `E(\cdot,s;\mathsf a^{s-s_1}\varphi)` on a right half-plane `\{\re s>\tau_1\}\subseteq U`). Also rename reserved `t,t_0` -> `\tau_2,\tau_0` and clarify arbitrary `(K,\mathsf a,\iota_Y)` in `(b)`. |
| `P4.S7.R17.L4` | `GlobalTheory.ThK.Dbl.RealInv` | **WRONG** | **(1) Wrong exponent in `(b)(i)` (`BadFactor`, `HodgeTateFromSandwich.lean:44-46, 92`)**: TeX writes `f_v(p_0 k)=\chi_W(\det\mathsf t)\abs{\det\mathsf t}_{\A_E}^{z+\mathsf n}` (and misleadingly calls `f_v` spherical at `s=z+\mathsf n/2` for `(\chi_W,K)` referencing `\cref{res:P4.S2.R01}~(e)`), whereas Lean has `IsSphAt K \chi_W v (z+\mathsf n/2) f_v`, so the exact exponent is `z+\mathsf n/2`, not `z+\mathsf n`. **(2) Wrong/incomplete lattice condition in `(b)(i),(ii)`**: `IntAt v g` (`HodgeTateFromSandwich.lean:39-40`) requires **both `g_v` and `g_v^{-1}`** to preserve `L_{X,v}` (essential at split places where preserving `L_{X,v}` does not force `\det g_v` to be a unit); also `p_0,\varkappa` and `u` must be stated as trivial outside `v` **including all archimedean places** (`At (evFin F v)`). **(3) Too-strong invariance hypothesis in `(a)` (`RealInv`)**: TeX requires `K_{X,\infty}`-invariance and `\Lie\U(X)_\infty`-derivative vanishing on all of `\mathcal S_\infty`, whereas `RealQuot` only assumes them on `\mathrm{Pol}(M)`. Also recall `c_\Weil,\zeta_{\mathrm{int}}` from `L3`(b). |
| `P4.S7.R17.L5` | `GlobalTheory.ThK.Dbl.LocMeas` | **DEVIATION** | Part `(c)` (`LocUnr`, `HodgeTateFromSandwich.lean:77-84`) leaves `K\le G_2(Y)(\A_F)` and `\iota_Y` unintroduced/unquantified, misidentifies `f_v`'s domain as `G_2(Y)(F_v)` instead of `G_2(Y)(\A_F)`, and states `"(Reproduced from \cref{res:P4.S3.R13b}.)"` even though `\cref{res:P4.S3.R13b}` used `\chi_v^{-1}`, matrix coefficient `c_v`, `\re s>\mathsf n`, and inert hypothesis `2\notin\fp_v`, whereas `LocUnr` uses `+\chi`, trivial `c_v`, `\re z>\mathsf n/2`, and no extra `2\notin\fp_v` assumption (already implied by goodness of `B`), with transformation law `f_v(p_0\varkappa)=\chi(\det\mathsf t)\abs{\det\mathsf t}_{\A_E}^{z+\mathsf n/2}` matching `L4`(b)(i). Also define `\varpi_w,\chi_w` in `(c)`. Parts `(a)`, `(b)`, `(d)` are exact. |
| `P4.S7.R17.L6` | `GlobalTheory.ThK.Dbl.toSo_of` | **DEVIATION** | **(1) Scope error in `(b)`**: preamble assumes `X` is definite (`\min(\mathsf r,\mathsf s)=0`), yet `(b)(i)` (`PolDense`, `PolDense.lean:17-21`) holds without definiteness, and `(b)(iii)` (`nz_move`, `CtSmallCone.lean:59-84`) explicitly disclaims definiteness of `V` while its proof cites `(b)(i)`. Move definiteness of `X` strictly into `(b)(ii)` (`SchToPol`) and clarify `\tilde G=\mathrm{re}(G;\tilde V,\tilde V',\tilde W)` (`\cref{res:P4.S7.R07}`) shares `I`. **(2) Missing hypothesis in `(c)` (`LeviEx`, `SchToPol.lean:25-28`)**: `W_1` (rank `\mathsf d_1`) and signature `\sig{\mathsf r}{\mathsf s}` of `W` are omitted. **(3) Missing `\Lean` root**: `GlobalTheory.ThK.Dbl.ToSo` is omitted from `\Lean{...}`. Typo in `(a)`: `"admissible local triple"` -> `"admissible complementary triple"`. |
| `P4.S7.R17` | `GlobalTheory.ThK.Dbl.NonZeroBot` | **EXACT** | Matches `NonZeroBot` (`PairsStable.lean:136-139`), `NonZeroAn` (`CTSmallCone.lean:229-232`), and `Leaves.nzV` (`CtSmallCone.lean:138-152`). Note `(c)` specialises Lean's `Below` (`PolDense.lean:28-30`) to the same `(F,E,\sigma,B,X)`, which is all `keyB_of`/`nzV` actually consumes (`KeyAOf.lean:61-70`), avoiding any forward dependency. (First root `NonZeroBot` differs from JSONL `nzV` cleanly because `(a)` is `NonZeroBot`.) |
| `P4.S7.R04` | `GlobalTheory.ThK.Dbl.hermLine_of'` | **EXACT** | Matches `PairsStable`, `PairsIrr`, `HermLine` (`PairsStable.lean:103-120`) verbatim. |
| `P4.S7.R05` | `GlobalTheory.ThK.Dbl.CoefLine` | **EXACT** | Matches `CoefLine` (`PairsStable.lean:121-130`) verbatim (with `0<\mu_{M'}(D_{M'})<\infty`). |
| `P4.S7.R06` | `GlobalTheory.ThK.PolZero` | **EXACT** | Matches `PolZero` (`CTSmallCone.lean:313-315`) with the `ThConst` hypothesis unfolded explicitly inside the statement per the `NAMED HYPOTHESES` convention (note `PolZero` proves `(B,G,X,\Weil,\Weil',R,R_f)` using `ThConst` at the same triple). |
| `P4.S7.R03` | `GlobalTheory.ThK.Dbl.GoodNe` | **EXACT** | Matches `GoodNe` (`PairsStable.lean:87-89`) and `ThConst` (`PairsStable.lean:96-101`). As `evidence.md` documents, `results_part4.jsonl` erroneously listed `polynomial_vanishing_of_compactness` as the first root; `GoodNe` + `ThConst` are the true statements of `R03`, independent of `p=q=0`. |
| `P4.S7.R03.discharge` | `(none pre-repair; prose cites PositivityTheory.ThKR.polynomial_vanishing_of_compactness)` | **EXACT** | Faithfully states the unconditional discharge of `R06` via `R03` (`CTSmallCone`/`TopPolarZero/PolZero.lean:35-46` via `Cpt.rapid`); add `\Lean{PositivityTheory.ThKR.polynomial_vanishing_of_compactness}` per W7. |

---

## Unit-by-Unit Detailed Findings and Fixes

### 1. Conventions & General Checks (W1--W12, C.1)
- **Completeness & File Order**: All 5 units `P4.S7.R17`, `P4.S7.R04`, `P4.S7.R05`, `P4.S7.R06`, `P4.S7.R03` appear in exact file order of `results_part4.jsonl` (indices 43--47), preceded by `P4.S7.R17.L1`--`L6` (per `Split REQUIRED`) and followed by Remark `res:P4.S7.R03.discharge`. Every unit has `\Origin{F}`, `res:<id>` label, and `\Lean{...}` line (except `res:P4.S7.R03.discharge`, fixed below).
- **Zero raw Lean identifiers in printed statements**: Confirmed across the entire file.
- **Routine verifications (`\LeanRef`)**: All `74` (`65` unique) `\LeanRef` calls were audited against Lean source; every one is genuinely routine (kind `(c)`) and no real argument hides behind any pointer. (In the repair, upgrade newly read declarations in `P4_S7_b.evidence.md`.)
- **Letter-hygiene (C.1)**: Despite Conventions listing `x,\eps,b,a,m,k,t,n,f,r,o,q,d,u,u_0,j` as reserved (and `s,t,s',t'` only exempted temporarily for `I_{s,t}`), several local variables violate C.1 or clash with mathematical symbols in the same scope: `k\in K` (`L1`, `L2`, `L4`), `t, t_0` (`L1`, `L3`), `2k`, `b+2`, `m` (`R17`), `v, b, u, z` (`R04`(c) proof, where `v` is also a finite place in lines 252--256!), `u, z` (`R06` proof), `\sigma` (`L5`(d) proof, clashing with CM conjugation), `F(u)` (`R03`(b) proof, clashing with the base field `F`), `c'` intra-proof collision (`L4`(b) proof). All are cleaned up.

### 2. Helper Lemma `P4.S7.R17.L1` — Verdict: `minor`
- **Lean Evidence**: `ContinuousFlat.lean:14-16` (`Stab2Cpt`), `PairsStable.lean:60-79` (`HgtEx`, `HgtInt`), `CartanBound2.lean` (full), `HgtIntOf.lean` (full), `IsCompactOfUnits.lean:1-241` (`St.*`), `HgtFin.lean:145-197`, `HgtArch.lean:95-148`, `CompactBound.lean:125-198`, `HgtCount.lean:1-85`.
- **Proof check**: Matrix adjugate identity `Hgt.graph_alg` (`HgtIntOf.lean:16-26`), geometric shell count `Hgt.integrable_of_count` (`HgtCount.lean:36-76`: chooses `k\in\N` with `2^{-k}<(b_0+1)^{-1}` so `2^{-t}b_0<1` for all `t\ge k` including `b_0=0`), and Cartan quadratic form bound all match Lean line by line.
- **Exact fix**:
  1. In `(c)`, state integrability for *any* height function `\mathsf a` relative to `K`, diagonal `\iota_Y`, and Haar measure `\mu` (`HgtInt`).
  2. Replace reserved letters `k\to\varkappa`, `t,t_0\to\tau,\tau_0`, `\xi\to\varsigma_0`, `b_w\to\beta_w`, `b_0\to\beta_0`, `j\to\ell`.

### 3. Helper Lemma `P4.S7.R17.L2` — Verdict: `major` (`WRONG` statement)
- **Lean Evidence**: `PairsStable.lean:33-59` (`DblW`, `BoxSec`, `SWFull`), `BoxSecX.lean:18-46` (`DblX`, `BoxSecX`, `SWFullX`), `RatEquiv.lean:140-230`, `SecLaw.lean`, `ThetaBox.lean`, `BoxFinA/B/C/V.lean`, `SecondFromFirstStatement.lean`, `EisCont.lean:60-109`, `SiegelWeilAnisoOf.lean:65-120`, `SWFull.lean:1-115`, `NormZeta.lean:16-23`.
- **Statement errors**:
  1. Line 65 (`SWFull`): claims `\hat E` matches `"\mathsf a^{s-s_0}\varphi_W on \{\re s>\tau_0\}"` (with unquantified `\tau_0`). In `SWFull`/`IsEisCont.half` (`Hypotheses2.lean:57`), `\hat E(s,z)` matches the **Eisenstein series** `E(z,s;\varphi_W):=\sum_{\gamma\in P_W(F)\backslash G_2(W)(F)}\mathsf a(\gamma z)^{s-s_0}\varphi_W(\gamma z)` on `\{\re s>\tau_0\}` (for some `\tau_0\in\R`).
  2. Line 56 (`DblW`/`DblX`): clarify that `\ell_W,\ell_X` each agree up to a Haar-dependent `c'>0` with every additive Haar `L^2`-pairing on `\Phi_1\boxtimes\overline{\Phi_2}`, and write out the symmetric `DblX` equations (`\theta_\Weil(\Phi_1)(g,h)\overline{\theta_\Weil(\Phi_2)(g',h)}` and `(\Weil(g,1)\Phi_1)\boxtimes\overline{\Weil(g',1)\Phi_2}`).
  3. Note `0<\mu_M(D_M),\mu_W(D_W)<\infty` by definiteness, eliminating any `0/0` totality concern in Lean's set average `⨍`.
- **Proof check**: Line 76 (`vac_kfin`, `BoxFinC.lean:78-126`) invokes `FinLevel` (`SecondFromFirstStatement.lean:17-25`): a `\Lambda`-invariant function is determined by evaluation on a finite set `\mathsf S_{\mathrm{fin}}` of purely finite-adelic shifts at each archimedean point `x`, where the Gaussian ODE forces evaluation at `x=0` to be injective. Refine line 76 to state this explicitly; replace `k\to\varkappa`, `u\to y`.

### 4. Helper Lemma `P4.S7.R17.L3` — Verdict: `major` (`DEVIATION` statement)
- **Lean Evidence**: `ContinuousFlat.lean:46-96` (`kpair_cont`), `HodgeTateFromSandwich.lean:55-63` (`NormZeta`), `NormZeta.lean:24-94` (`inv_scale`, `normZeta_of`), `Unfold0.lean:65-93`, `FarRight.lean:34-64`.
- **Statement deviations**:
  1. Line 85/89/92 (`kpair_cont`): `s_1\in\C` is never quantified, `\cref{res:P4.S2.R06}~(ii)` is cited as defining "continued Eisenstein family" (implicitly imposing `\chi|_{\A_F^\times}=\eta^c`), and `Y` is unnecessarily restricted to `\{X,W\}`. Spell out the exact `IsEisCont` hypotheses for an arbitrary definite hermitian or skew-hermitian `Y` of rank `\mathsf m\ge 1` (`(K,\mathsf a,\iota_Y)` as in `L1`, `s_1\in\C`, `U\subset\C` open connected with discrete complement, `\hat E` jointly continuous and holomorphic in `s`, matching `E(\cdot,s;\mathsf a^{s-s_1}\varphi)` on `\{\re s>\tau_1\}\subseteq U`).
  2. Line 89 & 100: rename reserved `t,t_0\to\tau_2,\tau_0`; clarify `(b)` holds for every `(K,\mathsf a,\iota_X)` as in `L1`.
- **Proof check**: Algebraic check of `inv_scale` and `normZeta_of` (`NormZeta.lean:68-93`) passes cleanly (`\abs{\det g}_{\A_E}=1`, `c_0\ne 0`); rename `c'` to `c_{\ell_X}>0`.

### 5. Helper Lemma `P4.S7.R17.L4` — Verdict: `major` (`WRONG` statement)
- **Lean Evidence**: `HodgeTateFromSandwich.lean:37-46, 86-101` (`locGrp`, `IntAt`, `OffAt`, `IsSphAt`, `BadFactor`, `RealInv`), `RealInv.lean:1-194`, `PresDOf.lean:16-127`, `NearUnits.lean:30-189`, `MemLam.lean:120-214`, `BadFactor.lean:22-192`, `SchrUnit.lean:19-31`, `CommuteTheta.lean:104-117`.
- **Statement errors**:
  1. Line 135 `(b)(i)`: prints exponent `z+\mathsf n` (`\abs{\det\mathsf t}_{\A_E}^{z+\mathsf n}`) and calls `f_v` spherical at `s=z+\mathsf n/2` for `(\chi_W,K)`. Lean (`IsSphAt K \chi_W v (z+\mathsf n/2) f_v`) has exponent **`z+\mathsf n/2`**! Moreover, `At (evFin F v)` means `p_0,\varkappa` (and `u`) have trivial components `=1` outside `v` **including at all archimedean places**, not merely finite places `w'\ne v`.
  2. Line 136 `(b)(ii)`: defines `K^T` using `"g_v preserves L_{X,v}"`, whereas `IntAt v g` requires **both `g_v` and `g_v^{-1}`** to preserve `L_{X,v}` (the same omission occurs in `(b)(i)` for `u` and in proof lines 144 & 148). At split places `g_v=(x,x^{-\mathsf T})`, preserving `L_{X,v}` does not force `\det x\in\cO_v^\times`.
  3. Line 132 `(a)`: states `K_{X,\infty}`-invariance and `\Lie\U(X)_\infty`-derivative vanishing globally on `\mathcal S_\infty`, whereas `RealQuot` restricts both to `\mathrm{Pol}(M)` (`R17`(a) only supplies `RealQuot`).
  4. `c_\Weil,\zeta_{\mathrm{int}}` used in `(b)(i),(ii)` should explicitly cross-reference `L3`(b).
- **Proof check**:
  - Line 146 (`G_z(1) = c'\,c_\Weil(1) > 0`): `c'` collides with the second Heisenberg eigenvalue `c'\ne c` in line 144 and was never introduced as the `\ell_X`-scaling constant; rename to `c_{\ell_X}>0` (and `k\to\varkappa`).
  - Line 144/148: fix `"stabilises L_{X,v}"` -> `"g` and `g^{-1}` preserve `L_{X,v}"`.
  - Redid `VacFix2` (`PresDOf.lean:63-126`) and `BadFactor.lean:96-192`: confirmed exact (`c_v^2=1`, `c_v>0` -> `c_v=1`, measure positivity `\{g:c_\Weil(g)\ne 0\}\cap K^T` open nhd of `1` inside compact open subgroup).

### 6. Helper Lemma `P4.S7.R17.L5` — Verdict: `major` (`DEVIATION` statement)
- **Lean Evidence**: `HodgeTateFromSandwich.lean:51-53, 64-85, 102-105` (`locD`, `EulerProd`, `LocMeas`, `LocUnr`, `DProd`), `LocMeas.lean:1-91`, `EulerA.lean:1-91`, `EulerProd.lean:165-229`, `LocUnr.lean:1-37`, `LocUnrSplit.lean:1-309`, `LocUnrInert.lean:1-246`, `EulerHalf.lean:1-63`.
- **Statement deviations**:
  1. Line 161 `(c)`: `"(Reproduced from \cref{res:P4.S3.R13b}.)"` is misleading/inaccurate because `P4.S3.R13b` stated `c_v`, `\chi_v^{-1}`, `\re s>\mathsf n`, and `2\notin\fp_v`, whereas `LocUnr` uses trivial `c_v`, `+\chi`, `\re z>\mathsf n/2`, and relies on goodness of `B` in the preamble (`2\notin\fp_v` at inert places).
  2. Line 161 `(c)`: `K` and `\iota_Y` are unintroduced, and `f_v` has domain `G_2(Y)(\A_F)` (`IsSphAt K \chi v (z+\mathsf n/2) f_v`), not `G_2(Y)(F_v)`. Spell out `f_v(p_0\varkappa)=\chi(\det\mathsf t)\abs{\det\mathsf t}_{\A_E}^{z+\mathsf n/2}` for `p_0,\varkappa` trivial outside `v` (including `\infty`), matching `L4`(b)(i), and define `\varpi_w,\chi_w`.
- **Proof check**: Checked `LocUnrSplit` (lines 276--305) and `LocUnrInert` (lines 213--240): `charFam \chi w = \{\chi_w(\varpi_w)\}` (no inverse) matches `L_v(z+\mathsf n/2-i,\chi_v)` and `IsSphAt` with `+\chi`! In `(d)` proof, rename `\sigma>0` -> `\sigma_0>0`.

### 7. Helper Lemma `P4.S7.R17.L6` — Verdict: `major` (`DEVIATION` statement)
- **Lean Evidence**: `ConvOfCpt.lean:16-129` (`ToSo`/`toSo_of`), `SchToPol.lean:12-28` (`SchToPol`, `LeviEx`), `ConeHypotheses/PolDense.lean:17-21`, `ExistsIsGauss.lean:95-199`, `PolDense.lean:11-39`, `LeviEx.lean:11-96`, `ConeHypotheses/CtSmallCone.lean:59-85` (`nz_move`).
- **Statement issues**:
  1. `(b)` places `X` definite (`\min(\mathsf r,\mathsf s)=0`) in the preamble, contradicting `(b)(i)` (`PolDense`, no definiteness) and `(b)(iii)` (`nz_move`, explicitly non-definite `V` while invoking `(b)(i)`!). Move `X` definite into `(b)(ii)` (`SchToPol`) only, and align `\tilde G=\mathrm{re}(G;\tilde V,\tilde V',\tilde W)` (`\cref{res:P4.S7.R07}`).
  2. `(c)` (`LeviEx`): add `W_1` of rank `\mathsf d_1` and signature `\sig{\mathsf r}{\mathsf s}` of `W`; rename `m\to\mathsf m`.
  3. `(a)`: `"admissible local triple"` -> `"admissible complementary triple"`; add `GlobalTheory.ThK.Dbl.ToSo` to `\Lean{...}`.
- **Proof check**: All steps follow `ConvOfCpt.lean`, `ExistsIsGauss.lean`, `CtSmallCone.lean`, `LeviEx.lean` cleanly.

### 8. Proposition `P4.S7.R17` — Verdict: `minor` (statement `EXACT`)
- **Lean Evidence**: `PairsStable.lean:136-139` (`NonZeroBot`), `CTSmallCone.lean:229-232` (`NonZeroAn`), `BotAsm.lean:1-150`, `NonZero.lean:1-110`, `CtSmallCone.lean:138-152` (`nzV`), `KeyAOf.lean:1-75`.
- **Checks**:
  - Euler-product analytic continuation equation `eq:P4.S7.R17.euler` rechecked: `2(\mathsf k-i)=\mathsf d-2i > -\mathsf d` for `0\le i<\mathsf n<\mathsf d=2\mathsf k`, valid for `P4.S7.R16`(a); `\re(z+\mathsf n/2-i)>1` for `\re z>\mathsf n/2`; `L^\emptyset(s,\chi_W)=\prod_{v\notin T}L_v(s,\chi_{W,v})` by ramification of `\chi_W` above `T` (`hasProd_off`).
  - Part `(c)` reconstructs `KeyB` clause 2 directly from `P4.S7.R07`, `P4.S7.R08`, `L6`(b)(iii), and `L6`(c) without forward reference to `P4.S7.R11`.
- **Exact fix**: Replace reserved proof letters `2k, k-i` -> `2\mathsf k, \mathsf k-i`, `b+2` -> `\mathsf b+2`, `m` -> `\mathsf m`, `t_0` -> `\tau_0` (matching `L3`(b)), and align `(a)` proof references with fixed `L4`(b)(i) and `L5`(c).

### 9. Proposition `P4.S7.R04` — Verdict: `minor` (statement `EXACT`)
- **Lean Evidence**: `PairsStable.lean:103-120`, `FdEqZero.lean:28-52, 98-123`, `HermCpt.lean:23-208`, `PairsFin.lean:1-14`, `PairsB.lean:67-213`, `PairsL.lean:203-209`, `PairsD.lean:141-252`, `PolFin.lean:1-48`, `HermRank.lean:14-123`, `RankPolData.lean:1-45`, `HermAbs.lean:12-77`, `FinOrbit.lean:12-102`.
- **Checks**: All three parts match Lean verbatim. Baire category, `exists_tmul_mem`, `polFin` finite-dimensional `K_{W,\infty}`-orbit stability under `\Lie\U(W)_\infty` (since `\theta_w=I` on definite `W`), Riesz equivariant map `T_w` placing `T_w(L(z))\in Z\cap Z^\perp=\{0\}` (`HermAbs.lean`), and `PairsIrr` application are all verified.
- **Exact fix**: In proof of `(c)`, eliminate clash with finite place `v\in T` and reserved `u,b,z` by renaming linear maps `u,v,v'\to\Upsilon_0,\Upsilon_1,\Upsilon_2`, forms `c,b\to\mathfrak c,\mathfrak b`, dummy `f\to \mathbf y_0`, and `u(y)(zh)` -> `\Upsilon_0(y)(gh)` (`z\in\mathrm{orb}\to y_1`).

### 10. Proposition `P4.S7.R05` — Verdict: `minor` (statement `EXACT`)
- **Lean Evidence**: `PairsStable.lean:121-130`, `CoefLine.lean:13-62`, `ContinuousFlat.lean:97-105`.
- **Checks**: Application of `L2` to `(V',W)` gives `\mathsf n=a'`, `\mathsf d=a+a'\ge a'`, so `\kappa_W=2` (`SWFull` `if a+a' < a' then 1 else 2`); Fubini gives `2\mu_{M'}(D_{M'})^{-1}` times `L^2`-norm (`0<\mu_{M'}(D_{M'})<\infty`).
- **Exact fix**: Replace `\phi_W(z)` with `\varphi_W(z)` to match `L2`(b), and note `0<\mu_{M'}(D_{M'})<\infty`.

### 11. Theorem `P4.S7.R06` — Verdict: `minor` (statement `EXACT`)
- **Lean Evidence**: `CTSmallCone.lean:313-316` (`PolZero`), `PairsStable.lean:96-101` (`ThConst`), `PolZero.lean:14-110`, `FdEqZero.lean:60-69`.
- **Checks**: Statement unfolds the `ThConst` hypothesis cleanly (`NAMED HYPOTHESES: P4.S7.R03`), proof matches `PolZero.lean` (`(1,0),(0,1)` then `(1,-c),(1,-c)` then `\lambda=0`).
- **Exact fix**: Replace reserved `u` in `I_{s,u}` with `(s,t)` (exempted for `I_{s,t}`) and `z=(\Psi,\Psi')` in line 331 with `y'=(\Psi,\Psi')`.

### 12. Proposition `P4.S7.R03` & Remark `P4.S7.R03.discharge` — Verdict: `minor` (statements `EXACT`)
- **Lean Evidence**: `PairsStable.lean:87-89, 96-101`, `GoodNe.lean:1-66`, `HeckeValueNotFiniteOrder.lean:1-116`, `ThConstFin.lean:13-16`, `ThConst.lean:1-172`, `ThConstAn.lean:55-117`, `ThConstMatch.lean:85-150`, `ThConstInv.lean:1-156`, `ThConstLoc.lean:1-155`, `Reductions/TopPolarZero/PolZero.lean:35-46`.
- **Checks**:
  - `GoodNe`: verified independence from `p=q=0`; `(a)` proof matches `goodNe` / `not_isOfFinOrder_val`.
  - `ThConst`: rechecked every character sign and `\det` power in `ThConst.lean:154-168` and `ThConstInv.lean:115-153` (`\beta(A(\cdot h_0),B(\cdot h_0)) = (\chi_1/\chi_2)_{v,\tau}(\det h_0)\abs{\det h_0}_v^{-\mathsf d/2}\beta(A,B)`, cancelling against `\overline{(\chi_1/\chi_2)_{v,\tau}(\det g_0)}\abs{\det g_0}_v^{\mathsf d/2}` on the left!).
- **Exact fixes**:
  1. Line 348 (`(a)` proof): fix `"(\mathsf p)\notin w_\tau^2"` -> `"\mathsf p\notin w_\tau^2"` (`HeckeValueNotFiniteOrder.lean:24`: `(p : 𝓞 E) ∉ W.asIdeal ^ 2`, an element, not an ideal!); also rename reserved scalars `M_0, N, a_0, z` -> `\mathsf m_0, \mathsf N, \mathsf a_0, \zeta_0`.
  2. Line 356 & 367 (`(b)` proof): rename `F(u)` -> `\Theta(u)` (avoids clash with base field `F`!).
  3. Line 367 (`(b)` proof): fix the transpose mix-up `"\beta(g_1^{\mathsf T}\,\cdot, B)=\xi(\det g_1)\,\beta(\cdot,B)"` -> `"\beta(g_1\,\cdot, B)=\xi(\det g_1)\,\beta(\cdot,B) for all g_1\in\GL_{\mathsf n_1}(F_v); specialising to g_1=g_0^{\mathsf T} (where g_0 represents u under \tau)..."`, matching `ThConstInv.lean:118-129` (`g_1 := g_0^{\mathsf T}` in `locBil`).
  4. `res:P4.S7.R03.discharge` (lines 370--373): add `\Lean{PositivityTheory.\allowbreak{}ThKR.\allowbreak{}polynomial\_\allowbreak{}vanishing\_\allowbreak{}of\_\allowbreak{}compactness}` right after `\end{remark}` per Rule W7.
