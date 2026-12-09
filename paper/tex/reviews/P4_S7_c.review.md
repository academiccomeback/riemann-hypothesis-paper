# Referee Review of `P4_S7_c` (`P4.S7.R10` and `P4.S7.R11`, including helper lemmas `P4.S7.R10.L1`--`L8` and `P4.S7.R11.L1`)

Chunk reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_c.tex` (with `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_c.evidence.md`), covering units `P4.S7.R10` and `P4.S7.R11` of `E:/Riemann Hypothesis/paper/blueprint/results_part4.jsonl` (11 numbered results in file order).
Pre-repair build check (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_c.tex" --name P4_S7_c_ref`): **OK** (25 pages, 0 undefined control sequences, 0 multiply defined labels, 0 internal undefined references, max overfull `\hbox` `8.29pt`).
Pre-repair Lean identifier check against `decls.sqlite`: all 73 `\Lean{...}` and 97 unique `\LeanRef{...}` declarations resolved (`Missing: 0`).

---

## STATEMENT AUDIT

| Result ID | First Lean Root (on `\Lean` line) | Verdict | What Differed (Pre-Repair) |
|---|---|---|---|
| `P4.S7.R10.L1` | `PositivityTheory.ThKF.kills0_of` (`Kills0`; plus `injPure_of`, `side_of`, `lams`) | **WRONG** | **Mathematical error in (c)**: line 20 includes an arbitrary nonzero scalar $C_*\in\C^\times$ in $I_{N_1}(\mathrm{Ev}(\nu_{\mathrm{rep}}(1,um)\Phi))(h') = C_*\,\chi(t)\abs{t}_{\A_E}^r I_{N_1}(\mathrm{Ev}(\Phi))(h'h_1)$ (absent in Lean `Br.rule`, and setting $u=m=t=h_1=1$ forces $C_*=1$ when $I_{N_1}\neq 0$; the proof also drops $C_*$ between lines 40 and 44). **Letter clashes**: uses $q,q_1$ for Witt indices while writing $q_\infty, q_f, q_{1,\infty}, q_{1,f}$ for quotient maps, plus C.1-reserved $q,n,n_1$. **Deviations**: `Br.fac` direction inverted ($\psi_{\varphi,v}\in\C^\times\Lambda_v(\varphi_v)$ instead of $\Lambda_v(\varphi_v)=a_{\varphi,v}\psi_{\varphi,v}$ for $a_{\varphi,v}\in\C$); missing non-vanishing hypothesis on $N_1$ to supply `Inj`; undefined $S_o(G)$, $S_o^{\mathrm{loc}}(G)$, $\mathrm{unip}_{H'}(\A_F)$, $N_{H'}(F_v)M_{H'}(F_v)$ (`N(H')`, `\mathrm{Levi}_{H'}` in `P4.S7.R08`). |
| `P4.S7.R10.L2` | `PositivityTheory.ThKG.Loc.Cone.coneIntegralFactorisation_of` (`ConeIntegralFactorisation`; plus `coneFacB_of`, `coneFactorisation_of_codimension_two`) | **DEVIATION** | **Undefined symbols**: $e_{\mathrm{ev}}$, $\nu_{\mathrm{rep}}$, $\rho_N$, $\nu$ (used in (i) before $X$ introduces it), $\varphi_{1,v}^0$, $\varpi_w$, $\cO_{E,v}^\times$, $\A_{E,v}^\times$, $\mathrm{iso}_B$, $\mathrm{iso}_A$. **Letter clash / notation mismatch**: $u(l)$ clashes with $u_v$ and C.1-reserved $u$ (`\mathrm{sh}_B`, `\mathrm{sh}_A`, $I_B$, $I_A$ in `P4.S7.R08`). **Totality**: truncated $\N$-subtraction/division for $z$ not explained explicitly via admissibility. |
| `P4.S7.R10.L3` | `PositivityTheory.ThKG.Loc.FL.fLocB_of` (`FLocB`) | **DEVIATION** | **Over-tied hypothesis / notation**: binds global $(K,\mu_K,\mu)$ and $\Lambda_{v_1}$ from `L2` whereas `FLocB` holds for any normalised local Haar measures $(m_{K,v_1},m_{\A_E,v_1})$ giving $K_{v_1}$ and $\cO_{E,v_1}^\times$ volume $1$; uses raw $\mathrm{iso}_B$, C.1-reserved $u(l)$, and undefined $S_o^{\mathrm{loc}}(G), S_o^{\mathrm{loc}}(G_1)$; totality of $z=\frac{a-(b+2)}{2}+1$ not flagged. |
| `P4.S7.R10.L4` | `PositivityTheory.ThKG.Loc.Bump.bumpA_fin` (`BumpA`, `BumpB`) | **DEVIATION** | **Dangling / undefined symbols**: inherits $Y_1$ and $\nu_{1,\mathrm{rep}}$ from `L2`, which never defined them; binds global $(K,\mu_K,\mu)$ from `L2` whereas `BumpA`/`BumpB` quantify over arbitrary normalised local archimedean measures $(m_{K,\infty},m_{\A_E,\infty})$ (`LocMeas`) and `BumpA` is restricted specifically to configuration~A ($q=q_1=0$). |
| `P4.S7.R10.L5` | `PositivityTheory.ThKG.CayleyTransformDarboux.realUniq` (`Loc.RealUniq`) | **DEVIATION** | **C.1 / section symbol clashes**: uses reserved $k$ for archimedean weight exponent and reuses $(X,W,M)$ for a general dual pair while `X` denotes character data throughout Section 7. **Omits details**: does not unpack the infinity-type formula for weight exponent (`HasExp`) or note $g\in\U(X_0)(F_\infty)$ has $g_{\mathrm{fin}}=1$. |
| `P4.S7.R10.L6` | `PositivityTheory.ThKG.CayleyTransformDarboux.archimedean_multiplicity_one_of` (`Loc.ArchimedeanMultiplicityOne`) | **DEVIATION** | **Over-constrained hypotheses**: assumes configuration~B or configuration~A ($V_1=V$ or $V'_1=V'$, $q=q_1=0$, and plane $H$ in $V/V'$), whereas Lean `ArchimedeanMultiplicityOne` only assumes `StepTy` ($\beta$-step or $\alpha$-step) plus adapted $H'$ in $W$. **Minor C.1 clash / unpacking**: uses reserved $r$ for exponent ($a/2, a'/2\in\R$) and does not spell out all three clauses (`unip`, `levi`, `cpt`) of $(\mathfrak{u}(W_\infty),K_{W,\infty})$-equivariance along $H'$. |
| `P4.S7.R10.L7` | `PositivityTheory.ThKG.Loc.unramifiedProportional_holds` (`UnramifiedMultiplicityOneProportional`; omitted `P4.S7.R10.lean_roots[0]`: `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne`) | **DEVIATION** | **Omitted primary Lean roots** (`ramifiedMultiplicityOne`, `UnramifiedMultiplicityOneProportional`, `UnramifiedDeterminedBySpherical`, `unramifiedDeterminedBySpherical_holds`, `RamifiedMultiplicityOne`). **Inherited over-restriction**: "as in L6" inherits `CfgB`/`CfgA` instead of `StepTy` + adapted $H'$. **Missing corollary**: omits the $c_0=0\implies\lambda_1=0$ specialisation (`UnramifiedDeterminedBySpherical`). Uses undefined $N_{H'}(F_v)M_{H'}(F_v)$. |
| `P4.S7.R10.L8` | `PositivityTheory.ThKG.Std.stdB` (`StdB`, `StdA`) | **DEVIATION** | **Undefined operators**: $e_v$, $e'_v$, and $\Lambda_v$ are never introduced in `L8` (which tries to inherit a single $e_{\mathrm{ev}}$ from `L2` while printing both $e_v$ and $e'_v$). **Existential vs fixed $s$**: writes "Put $s:=1$" instead of "$\exists s\in\{\pm 1\}$ (namely $s=1$)". **Visual clash & totality**: $\epsilon_v(w)$ ($w\in\Z$) clashes visually with real places $w\mid\infty$; totality of $\frac{a-(b+2)}{2}$, $\frac{b+2-a'}{2}$ not stated. |
| `P4.S7.R10` (incl. `Below` preamble) | `PositivityTheory.ThKG.LocB'` (`LocB'`, `LocA'`, `locB_of`, `locA_of`) *(blueprint puts `ramifiedMultiplicityOne` first on `R10`, placed on `R10.L7`)* | **DEVIATION** | **`Below` preamble**: omits "every good base datum $B_0$" and "as functions on $\U(W_0)(\A_{F_0})$" (`PolConst`), and uses C.1-reserved $m$. **Proposition statement**: hoists $G,G_1,R,R_1,K,\mu_K,\mu$ and vacuity clause before `(B)`/`(A)` fix their ranks; includes extraneous "and Haar measures" not in `LocB'`/`LocA'`; uses raw/undefined `\mathrm{iso}_0, \mathrm{iso}_B, \mathrm{iso}_A, \mathrm{shift}_B, \mathrm{shift}_A$ and C.1-reserved $u$ (`I_0, I_B, I_A, \mathrm{sh}_B, \mathrm{sh}_A` in `P4.S7.R08`); does not state exactness of truncated integer division for $z_0,z$. |
| `P4.S7.R11.L1` | `GlobalTheory.ThK.AnAll` (`AnAll`, `anAll_of`) | **EXACT** | Matches `GlobalTheory.ThK.AnAll` (`CTSmallCone.lean:294-298`) identically (only minor polish: recall ranks $(a,a')$ and link $S_o(G)$ to preamble). |
| `P4.S7.R11` | `PositivityTheory.ThKG.KeyB` (`KeyB`, `KeyA`, `RelA`, `keyB_of`, `keyA_of`) | **DEVIATION** | **C.1 letter clash**: defines scalar $k := C\Sigma' L^{S_0}(\dots)c_1$ in `(A)` (C.1-reserved $k$; should be $\kappa_0$ matching `P4.S7.R19`). **Binder scoping**: hoists $G,G_1,R,R_1$ and vacuity clause above `(B)`/`(A)`. **Totality**: does not state that admissibility makes $-\frac{a-(b+2)}{2}$ and $1-\frac{b+2-a'}{2}$ exact (`a>b+2` or `b+2>a'`, `a+a'` even). |

---

## Pre-Repair Tallies

- **Blockers found**: `0`
- **Majors found**: `4` (`P4.S7.R10.L1`, `P4.S7.R10.L7`, `P4.S7.R10.L8`, `P4.S7.R10`)
- **Wrong/deviating statements**: `1 WRONG` (`P4.S7.R10.L1`) + `9 DEVIATION` (`P4.S7.R10.L2`--`L8`, `P4.S7.R10`, `P4.S7.R11`); only `P4.S7.R11.L1` was `EXACT` pre-repair.
- **Unresolved items**: `0` (all issues below are directly fixable against the Lean archive).

---

## Detailed Per-Unit Review, Lean Evidence, and Exact Fixes

### 1. Helper Lemma `P4.S7.R10.L1` (`res:P4.S7.R10.L1`) — **Verdict: MAJOR (`WRONG` statement)**

**Lean evidence (`PROOF-READ`)**:
- `PositivityTheory.ThKF.kills0_of` (`Kills0Of.lean:54-86`), `PositivityTheory.ThKG.Loc.Kills0` (`SplitInv.lean:20-25`) — PROOF-READ.
- `PositivityTheory.ThKF.injPure_of` (`CuspidalClassOfWeilConvergence.lean:260-374`), `PositivityTheory.ThKG.Loc.InjPure` (`UnramifiedDeterminedBySpherical.lean:133-140`) — PROOF-READ.
- `PositivityTheory.ThKG.Loc.lams` (`Cross.lean:48-91`), `Br`, `Inj`, `Pt`, `Side`, `kerF`, `kerI`, `eqF`, `eqK`, `eqN`, `eqL` (`ISmulEqZero.lean:28-268`), `side_of`, `sideV`, `side_condition_vanishing`, `sideSo`, `so_slice` (`AdmissiblePureTensorSchwartz.lean:113-287`), `IsFiniteLocalEquivariantMap`, `IsArchimedeanLocalEquivariantMap` (`IsArchimedeanLocalEquivariantMap.lean:79-103`), `PositivityTheory.ThKF.injGen` (`CuspidalClassOfWeilConvergence.lean:72-176`) — PROOF-READ (`sideSo`..`eqL` and `injGen` bodies checked in `AdmissiblePureTensorSchwartz.lean`, `ISmulEqZero.lean`, `CuspidalClassOfWeilConvergence.lean`).

**Findings**:
1. **Wrong scalar $C_*$ in L1(c) and its proof**: Line 18 introduces `$C_* \in \C^\times$` and line 20 writes
   $I_{N_1}(\mathrm{Ev}(\nu_{\mathrm{rep}}(1,um)\Phi))(h') = C_*\,\chi(t)\abs{t}_{\A_E}^r I_{N_1}(\mathrm{Ev}(\Phi))(h'h_1)$.
   In Lean (`Br.rule`, `ISmulEqZero.lean:66-67`), there is **no** factor $C_*$ (`(1 : ℂ) * sc χ r t • ...`); indeed setting $u=m=t=h_1=1$ forces $C_*=1$ on any vector where $I_{N_1}(\mathrm{Ev}(\Phi))\neq 0$. The author confused `br_of`'s constant-term scalar $C$ (`T(mh) = C * M₁.I(...)`) with `Br.rule`, and in fact inserted $C_*$ in line 40 of the proof and then silently omitted it at line 44.
2. **Severe letter clash inside L1(c)**: Lines 11 and 15 use $q, q_1$ for Witt indices while lines 13–24 write $q_\infty, q_f, q_{1,\infty}, q_{1,f}$ for quotient maps, plus C.1-reserved $q, n, n_1, r, t, u$.
3. **Deviation in `Br.fac` direction and `Inj` hypothesis**: Line 17 writes $\psi_{\varphi,v} \in \C^\times \Lambda_v(\varphi_v)$, whereas `Br.fac` only assumes $\exists a\in\C,\ \Lambda_v(\varphi_v) = a\,\psi_{\varphi,v}$ (using `\Lambda_v` as a scalar multiple of `\psi_{\varphi,v}`, allowing $a=0$ when $\Lambda_v(\varphi_v)=0$). Line 22 invokes "injectivity in the sense of~(b)" for $N_1$ without stating that $N_1$ satisfies the non-vanishing hypothesis of~(b).
4. **Undefined local notation**: $S_o(G)$, $S_o^{\mathrm{loc}}(G)$, $\varphi_v^0$, ${\varphi'_v}^0$, $\mathrm{unip}_{H'}(\A_F)$, $N_{H'}(F_v)M_{H'}(F_v)$ (`N(H')` and `\mathrm{Levi}_{H'}` in `P4.S7.R08`). Also in proof line 29, `x \in S_o^{\mathrm{loc}}(G)` uses C.1-reserved $x$, and line 31 mentions taking a linear complement to $\mathrm{span}_\C S_o^{\mathrm{loc}}(G)$ to prove `so_slice` when `so_slice` (`AdmissiblePureTensorSchwartz.lean:113-137`) directly slices the $v_1$-component into $\mathrm{span}_\C S_o^{\mathrm{loc}}(G)$ (`span_soLoc` / injectivity of pure tensor product).

**Exact fix**: Add a concise conventions paragraph at the top of `P4_S7_c.tex` defining $S_o(G)$, $S_o^{\mathrm{loc}}(G)$, $\varphi_v^0, {\varphi'_v}^0$, $\mathrm{PolData}$, $\A_{E,v}^\times, \cO_{E,v}^\times$, and recalling `P4.S7.R08`'s $N(H'), \mathrm{Levi}_{H'}, I_0, I_A, I_B, \mathrm{sh}_A, \mathrm{sh}_B$; delete $C_*$ from L1(c) and line 40; rename $q_\infty, q_f, q_{1,\infty}, q_{1,f}$ to $\pi_\infty, \pi_f, \pi_{1,\infty}, \pi_{1,f}$ and $r,t,u$ to $\mathsf r_0,\mathsf t,\mathsf u$; drop $n,n_1$; fix $\Lambda_v(\varphi_v)=a_{\varphi,v}\psi_{\varphi,v}$ ($a_{\varphi,v}\in\C$); state non-vanishing for $N_1$ in the third bullet; state finite equivariance cleanly via $N(H')\cap\U(W)(F_v)$ and $\mathrm{Levi}_{H'}(\mathsf t,h_1)\cap\U(W)(F_v)$; fix `x` -> `\zeta_0` and `so_slice` description in the proof.

---

### 2. Helper Lemma `P4.S7.R10.L2` (`res:P4.S7.R10.L2`) — **Verdict: MINOR (`DEVIATION`)**

**Lean evidence (`PROOF-READ`)**:
- `coneIntegralFactorisation_of`, `coneFacB_of`, `coneFactorisation_of_codimension_two` (`ConeFactorisationOfCodimensionTwo.lean:32-85`) — PROOF-READ.
- `IdealId0.idealId0`, `idealId'`, `lines`, `memA`, `memB` (`IdealId0.lean:17-74`) — PROOF-READ.
- `Cone.gen` (`PureIte.lean:63-189`), `ideleFub`, `uLocP`, `tail`, `lim_tw`, `euler` (`FubMain.lean:23-286`), `measEx_of` (`ContinuousFc.lean:228-261`), `Bump.archCone_of` (`SlicePol.lean:290-330`) — PROOF-READ.
- `Fin.tate`, `Fin.finCone2_of` (`KAtCompact.lean:61-218`) — STATEMENT-READ (full signatures verified).

**Findings**:
1. Statement leaves $e_{\mathrm{ev}}$, $\nu_{\mathrm{rep}}$, $\rho_N$, $\varphi_{1,v}^0$, $\varpi_w$, $\cO_{E,v}^\times$, $\A_{E,v}^\times$ undefined inside `L2`, uses $\nu$ in~(i) before $X=(\alpha,\beta,S_0,Q)$ defines $\nu:=\alpha/\beta$, and writes unintroduced `\mathrm{iso}_B(H,H')`, `\mathrm{iso}_A(H,H')` instead of `I_B(H,H')`, `I_A(H,H')`.
2. Uses $u(l)$ for the cone shift (clashing with $u_v\in\C^\times$ in~(ii)--(iii) and C.1-reserved $u$) instead of $\mathrm{sh}_B, \mathrm{sh}_A$ (`\cref{res:P4.S7.R08}`).
3. Fails to explain Lean's truncated integer division for $z$ (vacuous junk integer if no triple exists; exact rational quotient $\ge 2$ when admissible triples exist).
4. Proof line 72 writes `q_w^{-\operatorname{ord}_w(\mathfrak{a})}` (`q_w` undefined and `q` is Witt index / C.1-reserved -> use `N(w)`).

**Exact fix**: Bind $(Y,Y_1,N,N_1,e_{\mathrm{ev}},\mathrm{sh},\nu_{\mathrm{rep}},\nu_{1,\mathrm{rep}},\rho_N,\varphi_{Y,v}^0,\varphi_{Y_1,v}^0,(e_1,e_2),z)$ explicitly in~(B) and~(A) using `I_B, I_A, \mathrm{sh}_B, \mathrm{sh}_A`; move $X=(\alpha,\beta,S_0,Q)$ (`\nu=\alpha/\beta`) above~(i) in scope or clarify $\nu$ dependence; define $\cO_{E,v}^\times, \A_{E,v}^\times, \varpi_w$ cleanly; add explicit Lean totality remark for $z$; replace `q_w` -> `N(w)` in proof line 72.

---

### 3. Helper Lemma `P4.S7.R10.L3` (`res:P4.S7.R10.L3`) — **Verdict: MINOR (`DEVIATION`)**

**Lean evidence (`PROOF-READ`)**:
- `FL.fLocB_of`, `FL.point` (`FLocBOf.lean:21-229`) — PROOF-READ.
- `FL.tate'`, `int_lin`, `ev_loc`, `rv_add`, `span_soLoc` (`SpanSoLoc.lean:21-183`) — PROOF-READ.
- `soStab_of` (`SoStab.lean:25-29`), `soEv_of'` (`SoZeroAOf.lean:6-7`) — PROOF-READ.
- `KInv.push`, `htEx`, `part_comm`, `kInv` (`KAtCompact.lean:20-331`), `unimodularity_holds` (`Unimod.lean:102-109`) — STATEMENT-READ (full signatures verified).

**Findings**:
1. Statement depends on global $(K,\mu_K,\mu)$ from `L2` whereas `FLocB` holds for any normalised local Haar measures $(m_{K,v_1},m_{\A_E,v_1})$ (`vol(K_{v_1})=vol(\cO_{E,v_1}^\times)=1`); uses raw $\mathrm{iso}_B$, $u(l)$, undefined $S_o^{\mathrm{loc}}(G), S_o^{\mathrm{loc}}(G_1)$, and omits totality explanation for $z=\frac{a-(b+2)}{2}+1$.
2. Proof lines 124–126 explain `m y_H = \sigma(t)^{-1} y_H` without pointing out `m^{-1} y_H = \sigma(t) y_H` (whence `\sigma(ts)`), and omit the factor `\sigma(s)` from `\iota_H(g_1^{-1}z_u)` in line 126 (in `FLocBOf.lean:39-41`, `P_2 = \sigma(a) \cdot \iota(g_1^{-1} z)`).

**Exact fix**: Formulate $\Lambda_{v_1}$ for any normalised local measures `(m_{K,v_1}, m_{\A_E,v_1})` (`LocMeas` at `v_1`, noting agreement with `L2`), use $I_B(H,H')$, $\mathrm{sh}_B(H,H';l)$, $S_o^{\mathrm{loc}}(G)$, note $z$ totality, and fix lines 124–126 (`m^{-1}y_H = \sigma(t)y_H`, `\sigma(s)\iota_H(g_1^{-1}z_u)`).

---

### 4. Helper Lemma `P4.S7.R10.L4` (`res:P4.S7.R10.L4`) — **Verdict: MINOR (`DEVIATION`)**

**Lean evidence (`PROOF-READ`)**:
- `Bump.bumpA_fin`, `bumpB_fin` (`BumpAFin.lean:8-13`), `genA`, `genB`, `kap_ex`, `bumpA_of`, `bumpB_of` (`BumpAOf.lean:27-291`) — PROOF-READ.
- `Bump.coreA`, `coreB` (`ContinuousOnRationalWeight.lean:61-191`), `Bump.tate`, `FT_gm` (`IntegrableConjPowGaussian.lean:160-274`) — PROOF-READ.
- `Bump.eiDense_of` (`ArchHeisOf.lean:114-159`), `Bump.core_bump` (`ExistsDensity.lean:12-64`) — STATEMENT-READ (full signatures verified).

**Findings**:
1. Statement leaves $Y_1$ and $\nu_{1,\mathrm{rep}}$ dangling from `L2` (where they were never defined) and references global $(K,\mu_K,\mu)$ rather than local archimedean measures $(m_{K,\infty},m_{\A_E,\infty})$; in Case (A), `BumpA` applies specifically to configuration~A ($q=q_1=0$).
2. Proof lines 182–189 use $H, H_k$ for test functions (clashing with the hyperbolic plane $H$) and C.1-reserved $b$ in line 187 (clashing with rank index $b$ in L4 itself!). Line 148 `\iota z \iota'^{\mathsf T}` should clarify `( \iota\otimes\iota' )(z)`. Line 182 Gauss-Fourier formula `\prod_w \frac{1}{2}(-\mathrm{i})^{\kappa_w} y_w^{\kappa_w} e^{-2\pi |y_w|^2}` was verified line-for-line against `FT_gm` (`IntegrableConjPowGaussian.lean:160-175`).

**Exact fix**: Explicitly unpack $(Y,Y_1,N,N_1,e_{\mathrm{ev}},\mathrm{sh},\nu_{\mathrm{rep}},\nu_{1,\mathrm{rep}},z)$ and normalised archimedean measures `(m_{K,\infty}, m_{\A_E,\infty})` in L4; rename `H, H_k` -> `F, F_k` and `b` -> `h_0` in Case~(B); write `(\iota_H\otimes\iota_{H'})(z)` in line 148.

---

### 5. Helper Lemma `P4.S7.R10.L5` (`res:P4.S7.R10.L5`) — **Verdict: MINOR (`DEVIATION`)**

**Lean evidence (`PROOF-READ`)**:
- `CayleyTransformDarboux.realUniq`, `cayley`, `darboux_ext`, `weilB_eq`, `good_unit`, `exists_rot` (`DarbouxExt.lean:24-265`), `exists_unit` (`ExistsTorus.lean:69-77`) — PROOF-READ.
- `PositivityTheory.ThKF0.schur` (`EqZeroOfTheta.lean:110-116`) — STATEMENT-READ (full signature verified).

**Findings**:
1. Statement reuses $(X,W,M)$ (`X` already denotes character data in Section 7) and C.1-reserved $k$ for the archimedean weight exponent; does not write out the explicit formula for weight exponent `HasExp B.emb \chi_W \mathsf m_W` or recall that $U(X_0)(F_\infty)$ denotes purely archimedean elements ($g_{\mathrm{fin}}=1$).
2. Proof line 208 writes $C_{\mathrm{cay}}^* J + J C_{\mathrm{cay}} = 0$ without conjugation/transpose; Lean (`DarbouxExt.lean:46`) checks $C_{\mathrm{cay}}^{\mathsf T} J + J \overline{C_{\mathrm{cay}}} = 0$. Proof also uses C.1-reserved $n, d, t, x, k_0$.

**Exact fix**: Write $(X_0,W_0,M_0)$ of ranks $(\mathsf n,\mathsf d)$ and signatures $\sig{\mathsf r}{\mathsf s},\sig{\mathsf r'}{\mathsf s'}$, dual-pair axioms via `\cref{res:P4.S1.R03}`, weight exponent $\mathsf m_W\colon\{w\mid\infty\}\to\Z$ with explicit formula $\chi_W(\mathsf t)=\prod_{w\mid\infty}(\mathsf t_w/\abs{\mathsf t_w})^{\mathsf m_W(w)}$ on $\A_{E,\infty}^\times$, and clarify $g_{\mathrm{fin}}=1$; fix $C_{\mathrm{cay}}^{\mathsf T} J + J \overline{C_{\mathrm{cay}}} = 0$ and replace C.1 letters in proof.

---

### 6. Helper Lemma `P4.S7.R10.L6` (`res:P4.S7.R10.L6`) — **Verdict: MINOR (`DEVIATION`)**

**Lean evidence (`PROOF-READ`)**:
- `archimedean_multiplicity_one_of`, `core`, `FD`, `FD.levi`, `FD.unip` (`ArchimedeanMultiplicityOneOf.lean:33-328`), `archimedean_multiplicity_one_of_lie` (`ArchimedeanMultiplicityOneOfLie.lean:12-16`), `IsPar`, `par_zero`, `par_line` (`ParZero.lean:50-197`), `exists_torus` (`ExistsTorus.lean:99-116`) — PROOF-READ.

**Findings**:
1. Statement over-restricts to configurations B and A, whereas Lean `ArchimedeanMultiplicityOne` (`StepTy`) only requires either $(a_1=a,a'_1+2=a',p_1=p,q_1+1=q,\chi=\beta,\mathsf r_0=a/2\in\R)$ or $(a_1+2=a,a'_1=a',p_1+1=p,q_1=q,\chi=\alpha,\mathsf r_0=a'/2\in\R)$ together with adapted $H'$ in $W$ (`IsArchimedeanLocalEquivariantMap`). Also should unpack all three clauses (`unip`, `levi`, `cpt`) of $(\chi,\mathsf r_0)$-equivariance under $(\mathfrak{u}(W_\infty),K_{W,\infty})$ explicitly and avoid C.1-reserved $r$.
2. Proof line 227 says `"annihilates the four parabolic nilpotent combinations"` while listing **three** (`cen`, `n_1`, `n_2` in `IsPar`, `ParZero.lean:60-63`); also uses C.1-reserved $r_1,s_1,m,b,t,x$.

**Exact fix**: State exact `StepTy` + adapted $H'$ hypotheses (noting configurations B and A are special cases), use $\mathsf r_0$, explicitly unpack `unip`, `levi`, `cpt`; in proof fix `"four"` -> `"three classes of"` and replace C.1 letters (`m,b,x,r_1,s_1,t` -> `\iota_{\mathrm{Ix}},\mathsf b,\xi_0,\mathsf r_1,\mathsf s_1,\mathsf t_0`).

---

### 7. Helper Lemma `P4.S7.R10.L7` (`res:P4.S7.R10.L7`) — **Verdict: MAJOR (`DEVIATION` + omitted primary `\Lean` roots)**

**Lean evidence (`PROOF-READ` / `STATEMENT-READ`)**:
- `unramifiedProportional_holds`, `unramifiedDeterminedBySpherical_holds`, `parDec` (`UnramifiedDeterminedBySphericalHolds.lean:20-161`) — PROOF-READ.
- `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne` (`RamifiedMultiplicityOne.lean:15-17`), `ramifiedMultiplicityOne_of_bernstein`, `pair_multiplicity_one_ramified` (`RamifiedMultiplicityOneOfBernstein.lean:59-311`), `trans_inv`, `mod_inv`, `swap_mid`, `red`, `aug_ker`, `local_multiplicity_one_irreducible_GL` (`LocalMultiplicityOneIrreducibleGL.lean:61-274`), `PositivityTheory.KCo.irr_ind` (`TopOfMap.lean:96-140`) — PROOF-READ.
- `dixmier_commutant_scalar`, `irrF'`, `rank_SB` (`SlopeTestRemainingChoices.lean:33-180`) — STATEMENT-READ (full signatures verified).

**Findings**:
1. **Omitted `\Lean` roots**: `P4_S7_c.tex` line 240 omitted `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne` (the very first entry of `P4.S7.R10.lean_roots`, promised for `L7` in `evidence.md`!) as well as `UnramifiedMultiplicityOneProportional`, `UnramifiedDeterminedBySpherical`, `unramifiedDeterminedBySpherical_holds`, and `RamifiedMultiplicityOne`.
2. **Statement deviations**: "as in L6" inherited `CfgB`/`CfgA` over-restriction instead of `StepTy` + adapted `H'`; `L7(a)` omits the explicit $c_0=0\implies\lambda_1=0$ corollary (`UnramifiedDeterminedBySpherical`); uses undefined $N_{H'}(F_v)M_{H'}(F_v)$ instead of `N(H')`, `\mathrm{Levi}_{H'}` (`IsFiniteLocalEquivariantMap`).
3. **Proof polish**: C.1-reserved $b, n, k$ (`\psi_0`, `\mathsf n`, `\eta_k`), clarify surjectivity `p_{1,v}(\mathcal S((V_1\otimes W_1)(F_v)))=\Pi_{1,v}(G_1)` in the `rank_SB` deduction, and note parenthetically that the formalization also provides an independent geometric-filtration proof via `ramifiedMultiplicityOne`.

**Exact fix**: Add all omitted `\Lean` roots to L7; update hypotheses to exact `StepTy` + adapted `H'` + explicit finite-place equivariance (`IsFiniteLocalEquivariantMap`); include `c_0=0 \implies \lambda_1=0` in~(a); fix proof symbols (`b, n, k`) and add parenthetical note about `ramifiedMultiplicityOne`.

---

### 8. Helper Lemma `P4.S7.R10.L8` (`res:P4.S7.R10.L8`) — **Verdict: MAJOR (`DEVIATION` — undefined operators in statement)**

**Lean evidence (`PROOF-READ`)**:
- `Std.stdB`, `stdA`, `data`, `nu_data`, `eps_eq` (`ExistsVol.lean:85-288`), `std_mul`, `pRam_low`, `pRam_ne`, `std_pair`, `omA_std`, `omB_std` (`SmallFSing.lean:33-241`), `lin_uniq`, `ev0W`, `ev0B`, `evA`, `evB`, `cone_val` (`ConeVal.lean:25-203`), `detB`, `detA`, `int_ev`, `int_cone` (`SplitProd.lean:16-258`), `gI_small`, `gI_big`, `gI_gauss` (`IntIndPow.lean:128-252`), `idele_int` (`IdeleInt.lean:148-189`) — PROOF-READ.

**Findings**:
1. **Undefined operators $e_v, e'_v, \Lambda_v$ in L8 statement**: Lines 269–275 write $p_{1,v}(e_v(\varphi))\neq 0$, $p'_{1,v}(e'_v(\varphi'))\neq 0$, $p'_{1,v}(\Lambda_v(\varphi'))$, and $p_{1,v}(\Lambda_v(\varphi))$ without ever introducing $e$, $e'$, $(e_v,e'_v)$, or normalised local measures defining $\Lambda_v$! (Moreover, `L2` only defined a single $e_{\mathrm{ev}}$, whereas `L8` requires BOTH $e$ and $e'$ simultaneously.)
2. **Existential sign `s` and totality**: `StdB`/`StdA` state $\exists s\in\{\pm 1\}$ (`s=1` suffices); $\epsilon_v(w)$ ($w\in\Z$) collides visually with $w\mid\infty$; exactness of $\frac{a-(b+2)}{2}$ and $\frac{b+2-a'}{2}$ under admissibility needs noting.
3. **Proof inaccuracies (minor)**: Line 291 says `"additive phase multiplication and matrix translation by l_{\tau_v}"`, conflating the two split components (`int_cone` has phase multiplication $\psi_v(-(l_{\tau_v\circ\sigma} Z_{\mathrm{last},\mathbf{e}_0}))$ by $l_{\tau_v\circ\sigma}$ and top-right matrix entry shift $+l_{\tau_v}$ by $l_{\tau_v}$); line 295 writes `"translating l_{\tau_v\circ\sigma} by \varpi_v^{-c_v}"` where the change of variables $l_{\tau_v\circ\sigma}\mapsto \varpi_v^{-c_v} l_{\tau_v\circ\sigma}$ is multiplicative rescaling; line 281 uses C.1-reserved $m$ (`\mathsf m_v`).

**Exact fix**: Introduce $e, e'$ with their `I_0 / I_B / I_A` compatibility hypotheses and normalised local measures `(m_{K,v},m_{\A_E,v})` defining $\Lambda_v$ explicitly in `L8`; phrase $\exists s\in\{\pm 1\}$ (namely $s=1$); replace $\epsilon_v(w)$ by $\epsilon_v(z_0)$; add totality note; fix line 281 (`m` -> `\mathsf m_v`), line 291 (split phase $l_{\tau_v\circ\sigma}$ vs shift $l_{\tau_v}$), and line 295 (`translating` -> `multiplicatively rescaling`).

---

### 9. Preamble (`stepFac`, `Below`) + Proposition `P4.S7.R10` (`res:P4.S7.R10`) — **Verdict: MAJOR (`DEVIATION`)**

**Lean evidence (`PROOF-READ`)**:
- `PositivityTheory.ThKG.LocB'`, `LocA'`, `Below`, `Claim` (`PolDense.lean:22-65`) — PROOF-READ.
- `locB_of` (`LocBOf.lean:17-250`), `locA_of` (`LocAOf.lean:17-174`), `Hyp2`, `wT`, `stepFac_eq`, `prod_w`, `nu_eq`, `hasExp_div`, `cone_sum`, `pure_smul`, `ex_p_ne`, `one_const` (`StepFacEq.lean:17-96`), `hyp_of` (`HypOf.lean:13-18`), `br_of`, `fac_ev`, `fac_cone`, `ev_pol`, `nz_pure`, `bump_pt`, `coneI_eq`, `tens_step` (`MemPolData.lean:22-201`), `coneFac_of` (`ConeFacOf.lean:17-20`) — PROOF-READ.
- Notice downstream `P4_S7_d.tex` line 294/333 cites `res:P4.S7.R10` for the arbitrary-$q$ codimension-2 cone factorisation proved in `res:P4.S7.R10.L2`~(A).

**Findings**:
1. **`Below` preamble (`line 318`)**: Omits `"for every good base datum B_0"` (implied by `IsMatched`) and omits `"for all h\in \U(W_0)(\A_{F_0})"` in `PolConst`, plus uses C.1-reserved $m$ -> $m_0$.
2. **Outer binder ordering & extraneous `"and Haar measures"` (`line 322`)**: Binds $G, G_1, R, R_1, K, \mu_K, \mu$ and `"and Haar measures"` before `(B)` and `(A)` specify ranks `(a,b+2)/(a,b)` vs `(b+2,a')/(b,a')`; `LocB'`/`LocA'` take only $(K,\mu_K,\mu)$ (local measures are built internally by `measEx_of`), and vacuity in `LocBOf`/`LocAOf` tests whether admissible triples exist for both $G$ and $G_1$.
3. **Raw Lean-derived symbols in statement**: Uses undefined `\mathrm{iso}_0(a,H')`, `\mathrm{iso}_B(H,H')`, `\mathrm{iso}_A(H,H')`, `\mathrm{shift}_B(\sigma,H,H')`, `\mathrm{shift}_A(H,H')`, and C.1-reserved $u$ instead of `P4.S7.R08`'s $I_0(V,H')$, $I_0(V',H')$, $I_B(H,H')$, $I_A(H,H')$, $\mathrm{sh}_B(H,H';\cdot)$, $\mathrm{sh}_A(H,H';\cdot)$. Does not state explicitly that under admissibility, $\frac{a-(b+2)}{2}$ and $\frac{b+2-a'}{2}$ are exact integers matching Lean truncated division.
4. *(Bookkeeping)* `results_part4.jsonl` puts `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne` first in `P4.S7.R10.lean_roots`; in `P4_S7_c.tex` it sits on `P4.S7.R10.L7`, while `LocB', LocA', locB_of, locA_of` sit on `P4.S7.R10` (documented in `evidence.md` and above).

**Exact fix**: Fix `Below` (`m_0`, `h\in\U(W_0)(\A_{F_0})`, `good base datum B_0`); move `G,G_1,R,R_1,e,e',K,\mu_K,\mu` and the vacuity clause inside `(B)` and `(A)`; remove `"and Haar measures"`; replace `\mathrm{iso}_*, \mathrm{shift}_*, u` by `I_0, I_B, I_A, \mathrm{sh}_B, \mathrm{sh}_A`; explicitly state exactness of truncated division under admissibility.

---

### 10. Helper Lemma `P4.S7.R11.L1` (`res:P4.S7.R11.L1`) — **Verdict: CORRECT (`EXACT` statement)**

**Lean evidence (`PROOF-READ` / `STATEMENT-READ`)**:
- `GlobalTheory.ThK.AnAll` (`CTSmallCone.lean:294-298`), `PositivityTheory.ThKF.anAll_of`, `exists_enlarge`, `kill_aug` (`ExistsEnlarge.lean:12-118`), `pure_mem_So` (`Factor.lean:64-90`) — PROOF-READ.
- `iLeft` (`InjPure.lean:28-30`) — STATEMENT-READ (full signature verified).

**Findings**: Exact statement and complete step-by-step proof matching `ExistsEnlarge.lean`. Only tiny polish: switch `U(` -> `\U(`, recall ranks `(a,a')` for clarity, and note `$B$` is good (implied by local matching).

---

### 11. Proposition `P4.S7.R11` (`res:P4.S7.R11`) — **Verdict: MINOR (`DEVIATION`)**

**Lean evidence (`PROOF-READ`)**:
- `PositivityTheory.ThKG.KeyB`, `KeyA`, `RelA`, `keyB_of`, `keyA_of`, `alg_B`, `alg_A` (`KeyAOf.lean:12-127`), `LeviEx` (`PolDense.lean:12-16`), `leviEx` (`LeviEx.lean:102-103`), `EvZero`, `EvCone`, `StabEx` (`CTSmallCone.lean:172-190`) — PROOF-READ.

**Findings**:
1. **C.1 letter clash**: Lines 417, 423, 454, 460 write $k := C\Sigma' L^{S_0}(\dots)c_1$ (C.1-reserved $k$; `P4_S7_e.tex` uses $\kappa_0$).
2. **Outer binder ordering & totality**: Line 404 refers to $G,G_1,R,R_1$ and vacuity before `(B)`/`(A)` specify ranks; totality of $-\frac{a-(b+2)}{2}$ and $1-\frac{b+2-a'}{2}$ when admissible pairs exist should be noted explicitly.
3. **Proof error (minor)**: Line 431 writes `"compact open stabiliser K"`, whereas $K\le\U(Y)(\A_F)$ is compact (`StabEx`, open only at finite places).

**Exact fix**: Replace $k$ by $\kappa_0$ in `(A)` statement & proof; move `G,G_1,R,R_1` and the vacuity clause inside `(B)` and `(A)`; note totality for $z_0, z$; fix `"compact open stabiliser K"` -> `"compact stabiliser K"` in line 431 (and in `evidence.md` line 127); also put `keyB_of`, `keyA_of` cleanly alongside `KeyB`, `KeyA`.
