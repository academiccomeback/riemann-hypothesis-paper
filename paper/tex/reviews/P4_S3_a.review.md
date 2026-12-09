# Referee Review: `P4_S3_a` (`P4.S3.R01` to `P4.S3.R11d`)

Target body file: [`P4_S3_a.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S3_a.tex)  
Target evidence file: [`P4_S3_a.evidence.md`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S3_a.evidence.md)  
Reference source of truth: Lean archive at `E:/Riemann Hypothesis/lean-archive/lean/src` (`results_part4.jsonl`, units `P4.S3.R01`–`P4.S3.R11d` in file order).

---

## STATEMENT AUDIT

Every numbered result in [`P4_S3_a.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S3_a.tex) (13 results total: 10 blueprint units plus the 3 split lemmas `P4.S3.R10.L1`–`L3`) was checked statement-by-statement against the first Lean root on its `\Lean` line and its unfolded sub-definitions.

| ID | First `\Lean` root | Verdict | What differed |
|---|---|---|---|
| `P4.S3.R01` | `GlobalTheory.ThK.Dbl.IsDbl` | `WRONG` | Part (c) misstates `SD.orb` as an adelic integral "along $\{X\in M_{m\times n}(\A_E):(X,X)_A=T\}$" instead of the normalized quotient average over $D\subset\U(A)(\A_F)$ of the discrete rational sum over $\{X\in M_{m\times n}(E):(X,X)_A=-2T\}$ (`(-2 : ℤ) • T`, factor $-2$ missing); invents an unformalized "Hilbert--Schwartz space $H_{\mathrm{SW}}$" and "partial Fourier transform $T\mapsto\widehat T$" not present in `SD` / `CoefData`; prints raw camelCase `\mathrm{thetaMean}` and dot-notation `\mathrm{dd}.\rho_\psi` in the statement; `\Lean` line lists `GlobalTheory.ThetaMean.thetaMean` instead of `PositivityTheory.SiegelWeilFormula.thetaMean`. |
| `P4.S3.R01a` | `GlobalTheory.T.finite_field_quadratic_form_point_count` | `DEVIATION` | First `\Lean` root points to `P4.S3.R01b`'s quadric point-count theorem (which does not state the Gauss sum modulus identity) rather than `GlobalTheory.QuadricCount.gauss_normSq` / `GlobalTheory.CompanionTheory.SW.QuadricCount.norm_gauss`; statement reuses C.1-reserved letter $k$ for the finite field $\F_q$. |
| `P4.S3.R01b` | `GlobalTheory.CompanionTheory.SW.QuadricCount.count_mul_card` | `DEVIATION` | First `\Lean` root is the intermediate character-sum identity (`q N_s = \sum_t \psi(-ts)\sum_x \psi(t Q_B(x))`) rather than the actual theorem `GlobalTheory.CompanionTheory.SW.QuadricCount.quadric_count_even` (or `GlobalTheory.T.finite_field_quadratic_form_point_count`); statement reuses C.1-reserved letter $k$ for $\F_q$. |
| `P4.S3.R01c` | `GlobalTheory.CompanionTheory.SW.LGPrim.density_primitive` | `WRONG` | Part (a) (`LGPrim.core`) and part (b) (`GBall.density_near_value`) match Lean, except part (c) deviates/fails in both clauses: (i) its $M\ge 3$ sentence states a purely local self-dual-lattice claim whereas `LocGood.density_standard_lattice` proves a global cofinite-places ("almost all finite places $v$ of $F$") bound for the standard coordinate lattice $L_{b,v}$; (ii) its $M=2$ sentence is fabricated — neither "$v$ splits or is unramified with $q_v>3$" nor "the binary splitting condition" exists in Lean. What Lean (`SC.sharp`, `coreSharp`, `dens_unit`, `lattice_unit`, `oneVecBinaryMass_of`, `one_vec_bound`) actually proves is a sharp bound $\abs{D-1}\le q_v^{-M}+q_v^{-(2M-1)}\le 2q_v^{-M}$ for unit values $s\in\cO_v^\times$, yielding $\abs{m_v(s)(L_{b,v})-1}\le C q_v^{-2}$ cofinally when $M=2$. |
| `P4.S3.R10.L1` | `GlobalTheory.ThK.Dbl.SiegelWeilStd` | `DEVIATION` | Clashes letter `s` between signature `(r, s)` and complex parameter `s \in \C`; uses camelCase `\mathrm{thetaMean}` in statement; vague phrasing "odd and unramifiedness conditions at inert places and on $P$" instead of exact `GoodK` conditions ($2\notin\fp_v$, $q_v>3$, $\psi$ unramified at inert $v$ and at $v\in P$). |
| `P4.S3.R10.L2` | `GlobalTheory.ThK.Dbl.FrameConj` | `EXACT` | Statement matches `FrameConj` / `frameConj` verbatim (`exists_arch`, `exists_loc`, `exists_ad`). |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.Box.theta_inj` | `DEVIATION` | Part (b) falsely weakens `PolData`'s condition $\varphi_v = M.\mathrm{vac}_v$ at almost all finite places to "unramified at almost all finite places"; writes `(W,X)` vs `(X,W)`; omits that $K$ is the maximal compact stabiliser attached to $Y$ (respectively $X$); clashes $g$ in $f\otimes g$ with $g\in\U(A)(\A_F)$. |
| `P4.S3.R10` | `GlobalTheory.ThK.Dbl.SWAniso` | `WRONG` | Part (b) places $K$ on "the first-named variable space in the doubled group", which is false for `(A, Y)` (where the doubled group is $\U(Y\oplus -Y)$ attached to the second-named space $Y$); uses camelCase `\mathrm{thetaMean}` in `(b)(i)` and clashes `s` in `(r,s)`/`(r',s')` with $s, s_0\in\C$. |
| `P4.S3.R11` | `UpperTheory.Lit.Sw47.weilUnitary` | `DEVIATION` | Raw Lean-style identifiers `\mathrm{wittIdx}` and `\mathrm{coord}_\varepsilon` appear in the printed statement; attributes undefined `(\theta_\rho)_\rho` to `P4.S1.R01` (which uses `\mathrm{emb}_w`; `\theta_\rho` are the continuous archimedean homomorphisms on $\A_{E,\infty}$ of `P3.S4.R02`); writes $M_{2n\times m}(\A_E)$ alongside $(y,-y)\in M_{m\times 2n}(\A_E)$; omits explicit finite quotient volume check $\vol([\U(B)])\in(0,\infty)$. |
| `P4.S3.R11a` | `Formalism.BasicNotions.sigYD` | `EXACT` | Ranks, inequalities, signatures $\sigma_Y(j),\sigma_W(j)$, and step exponents $s^{\mathrm{div}}_j, s^\sharp_j, w^G_j$ match `Params.lean` (`Ranks`, `sExp`, `sExp'`, `wG`, `Fact*`) and `DataSpaces.lean` (`sigYD`) verbatim. |
| `P4.S3.R11b` | `Formalism.BasicNotions.factHCMono` | `WRONG` | Multiple statement errors: (1) Part (a) asserts separation $\ge(t+3)/2$ from $-e_{q_0}(\rho)$ for every element of $P(\rho)$ (which falsely includes $+b_i(\rho), e_q(\rho)$ and even $e_{q_0}(\rho)$ itself), whereas `TPar.Centred` (`DataTheta.lean:550-554`) applies to $\{u_l(\rho)\}\cup\{v_l(\rho)\}\cup\{-b_i(\rho)\}\cup\bigcup_{q\ne q_0} B(-e_q(\rho),t)$; (2) Part (b) adds $\alpha_T,\alpha_S$ instead of subtracting them (`shiftPar (-c) S` in `eq_signed_iff`), inserts $B(-e_{j+1}(\rho)-\frac12,t)$ instead of $B(0,t)$ in $\mathbf S_1'$, uses ill-typed `(-\mathrm{HC}^Y_j, -\mathrm{HC}^Y_{j+1})`, and misstates the $j=m$ end-step theorem (`lastStep_param` relates $\mathbf P^B_{m-1}$ and $\mathbf P^B_m$ via an antitone partition $\nu$ extended by $t$ zeros, NOT matching $\Xlast$ inside $\Xdef m$); (3) C.1-reserved letter `a` is reused twice (`0\le a<\ell` and `\lambda_j(\rho)_{a+1}`); inconsistent boldface on `u_l, v_l`. |
| `P4.S3.R11c` | `Formalism.IndefR.Lift.attChr` | `WRONG` | (1) Switches from $\sigma_\rho$ to undefined $\theta_\rho$ in the infinity-type definition; (2) Axiom (2) omits the inverse on $\chi_{j,P}$ (`IsRes H P (c.chi (j+1) P)⁻¹` in `ChainParSucc.lean:43`, matching `(C6)` of `P6.S3.R01`); (3) Axiom (3) inserts an unformalized global finite-order Hecke twist character $\xi$ into `ChainTw.Twist`, whereas `Twist`/`Twist.Is` (`IsLevMeas.lean:24-41`) carries only finite sets $P_g', Q$ and local residue characters $\xi_P\ne 1$ (with $H=\{h: h_P=1\ (P\in P_g')\}$, $\chi_H=1$). |
| `P4.S3.R11d` | `GlobalTheory.nonempty_hFrame` | `DEVIATION` | Unused symbol $\mathfrak c_K$ in preamble; reuses reserved letter `a` in (a)(ii) (`a\mapsto \omega_\kappa(a\bmod g_\kappa)^{-2j}`) and states "units prime to $g_\kappa$" where `IsMu0.atg` checks values at global units equal to positive integers $z$ coprime to $g_\kappa$; writes "lie in $\LL$" instead of "lie in $\sigma_{\LL}(\LL)$" and omits "uniformiser values of $\chi_\Psi$"; Part (b) omits the essential disjointness hypothesis $p_{de}\notin S$ (resp. $p'_{de}\notin S$) required by `isTwist_of_isDelta`. |

---

## Pre-Repair Tallies

- **Blockers found**: `0` (all 10 blueprint units are present in exact `results_part4.jsonl` file order with valid labels, `\Origin`, `\Lean`, and zero undefined control sequences on build).
- **Majors found**: `8` (`P4.S3.R01`, `P4.S3.R01a`, `P4.S3.R01c`, `P4.S3.R10.L3`, `P4.S3.R10`, `P4.S3.R11`, `P4.S3.R11b`, `P4.S3.R11c`).
- **Minors found**: `4` (`P4.S3.R01b`, `P4.S3.R10.L1`, `P4.S3.R10.L2`, `P4.S3.R11d`).
- **Correct as written**: `1` (`P4.S3.R11a`).
- **Statements needing repair**: `11` (`5 WRONG`, `6 DEVIATION`; `2 EXACT`).

---

## Pre-Repair Build Check

Command:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_a.tex" --name P4_S3_a_ref`
Result: `OK  P4_S3_a_ref  pages=21  pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S3_a_ref\main.pdf`
`undefined references (expected for other sections): 82 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 2pt)`

---

## Per-Unit Referee Findings & Exact Fixes

### 1. `P4.S3.R01` (`res:P4.S3.R01`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `GlobalTheory.ThK.Dbl.IsDbl` (`Hypotheses2.lean:62-75`); `PositivityTheory.SiegelWeilFormula.Wk`, `SD`, `SD.T`, `SD.gram`, `SD.orb`, `SD.lamSet` (`AuxiliaryPrimeFunction.lean:15-127`); `nA`, `nF`, `IsNMap`, `CoefData`, `fc`, `IsND`, `s0`, `sec`, `thetaMean` (`DefsPlus.lean:16-83`).
- **Findings**:
  1. In `(c)`, `SD.orb` (`AuxiliaryPrimeFunction.lean:121-123`) is the quotient average over $D \subset \U(A)(\A_F)$ of the **discrete sum** over rational matrices $X \in M_{m\times n}(E)$ obeying $(X,X)_A = -2T$ (`d.gram (incM F X) (incM F X) = (-2 : ℤ) • T.1.1`), evaluating $T_\Phi(g^{-1}X)$ — **not** an integral over adelic matrices $M_{m\times n}(\A_E)$ with $(X,X)_A = T$.
  2. Part `(c)` mentions an unformalized "Hilbert--Schwartz space $H_{\mathrm{SW}}$" and "partial Fourier transform $T\mapsto \widehat T$" that do not appear in `SD`/`CoefData`. Actually `CoefData` specifies a covolume-1 fundamental domain $\mathcal G_N$ for $N(F)\backslash N(\A_F)$ in coordinates $\beta'\in \mathfrak n(\A_F)$ (`inFrame b (nb β') = fromBlocks 1 β' 0 1`), `IsND` asserts $\det T \ne 0$ for rational $T\in \mathfrak n(F)$, and `fc` integrates $f(n(\beta')x)\psi(-\operatorname{Tr}_{\A_E/\A_F}(\operatorname{Tr}(T\beta')))$ over $\mathcal G_N$.
  3. Printed statement uses raw Lean-like identifiers `\mathrm{thetaMean}` and `\mathrm{dd}.\rho_\psi`, and `\Lean` cites `GlobalTheory.ThetaMean.thetaMean` (the `WO`-valued functional of `P4.S3.R11`) rather than `PositivityTheory.SiegelWeilFormula.thetaMean` (`DefsPlus.lean:73-77`).
- **Exact fix**: Rewrite `(c)` strictly to match `SD`, `CoefData`, `IsND`, `SD.orb`, and `fc`; replace `\mathrm{thetaMean}` with $I(\Phi)(x)$ and `\mathrm{dd}.\rho_\psi` with $\rho_{\psi,\mathrm{dd}}$ (or $\rho_\psi$ attached to $\mathrm{dd}$); add `PositivityTheory.SiegelWeilFormula.thetaMean` to `\Lean`.

### 2. `P4.S3.R01a` (`res:P4.S3.R01a`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `GlobalTheory.QuadricCount.gauss_normSq` (`CardQuadricSubSqLe.lean:32-65`); `GlobalTheory.CompanionTheory.SW.QuadricCount.quadForm`, `gauss_mul_conj`, `norm_gauss` (`FiniteFieldQuadraticFormPointCount.lean:13-83`).
- **Findings**:
  1. First `\Lean` root is `GlobalTheory.T.finite_field_quadratic_form_point_count`, which is `P4.S3.R01b`'s quadric point count and does not state the Gauss sum norm! First `\Lean` root must be `GlobalTheory.QuadricCount.gauss_normSq` (or `GlobalTheory.CompanionTheory.SW.QuadricCount.norm_gauss`, noting `gauss_normSq` holds for general finite dimension $n\ge 1$).
  2. Reuses C.1-reserved letter `k` for the finite field throughout statement and proof; use $\F_q$.
  3. Proof attributes Gauss sums to `\cref{res:A.8.6}`, whereas `A.8.6(ii)` only states the quadric point-count inequality (whose own proof appeals to Gauss sums). Also `P4_S3_a.evidence.md:24` cites non-existent `GlobalTheory.CompanionTheory.SW.QuadricCount.gauss_mul_card` (actual name: `gauss_mul_conj`).
- **Exact fix**: Put `GlobalTheory.QuadricCount.gauss_normSq` first on `\Lean{...}` (adding `gauss_mul_conj`, `norm_gauss`), replace $k$ with $\F_q$, clarify `(Lidl--Niederreiter, Finite Fields, Theorem 5.15, used in \cref{res:A.8.6}~(ii))`, and fix `gauss_mul_conj` in `evidence.md`.

### 3. `P4.S3.R01b` (`res:P4.S3.R01b`) — Verdict: `minor`
- **Lean evidence (`PROOF-READ`)**: `GlobalTheory.CompanionTheory.SW.QuadricCount.count_mul_card`, `card_quadric_even`, `quadric_count_even` (`FiniteFieldQuadraticFormPointCount.lean:84-165`), `GlobalTheory.T.finite_field_quadratic_form_point_count`.
- **Findings**:
  1. First `\Lean` root `count_mul_card` is only the intermediate character-sum identity (`q N_s = ...`); the actual theorem matching both printed bounds $\le \frac{q-1}{q}q^M \le q^M$ is `GlobalTheory.CompanionTheory.SW.QuadricCount.quadric_count_even`.
  2. Reuses C.1-reserved letter `k` for $\F_q$ in statement and proof.
- **Exact fix**: Reorder `\Lean` so `GlobalTheory.CompanionTheory.SW.QuadricCount.quadric_count_even` is first, and replace $k$ with $\F_q$. Checked the hand calculation: $q N_s - q^{2M} = \sum_{t\in\F_q^\times}\psi(-ts)\sum_x\psi(t Q_B(x))$, $q-1$ terms of modulus $q^M$, triangle inequality and division by $q$ give $\frac{q-1}{q}q^M\le q^M$.

### 4. `P4.S3.R01c` (`res:P4.S3.R01c`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `LocalQuadraticDensityNearOne.lean:1-304` (`real_bound`, `core`, `density_primitive`); `PrimitiveVectorQuadraticLevelMeasure.lean:1-327` (`measure_residue_class`); `LocalQuadraticDensityBoundNonzero.lean:200-456` (`bound_step`, `density_near_value`); `RankOneLocalDensityAlmostAll.lean:29-218` (`local_mass`, `density_standard_lattice`); `SharpCount.lean:13-203` (`sum_sq_scale`, `gauss_const`, `sharp`, `sharpCount`); `OneVecBinaryMassOf.lean:12-309` (`coreSharp`, `dens_unit`, `lattice_unit`, `oneVecBinaryMass_of`); `MassTop.lean:5` (`oneVecBinaryMass`); `SiegelDensitiesLowAOf.lean:111-131` (`one_vec_bound`).
- **Findings**:
  1. Parts `(a)` and `(b)` statements match Lean (`LGPrim.density_primitive` and `GBall.density_near_value`). However, proof `(b)`'s parenthetical bound explanation (`"comparing the k=0 main term with the higher-shell sum bounded by \sum_{k\ge 1} q_v^{-(2M-2)k} \le 2 q_v^{-(M-1)}"`) is mathematically imprecise and does not reflect Lean's actual `bound_step` induction ($D = D_0 + q_v^{-(2M-2)}D'$, where $|D_0-1|\le q_v^{-(M-1)}+q_v^{-(2M-1)}$ and $q_v^{-(2M-1)} + q_v^{-(2M-2)}(1+2q_v^{-(M-1)}) \le q_v^{-(M-1)}$ for $M\ge 3, q_v\ge 2$); also uses C.1-reserved $k$ for residue field and shell depth.
  2. **Part `(c)` statement is wrong**:
     - Sentence 1 claims a purely local condition ("If $E_v/F_v$ is unramified over an odd place $v$ and $(L_v,h_v)$ is self-dual..."), whereas `LocGood.density_standard_lattice` proves a **global cofinite-places** statement ("for almost all finite places $v$ of $F$") for the standard $\cO_v$-lattice $L_{b,v}$ associated to an $F$-basis $b$ of $E$ (`trace_form_coords` + `rank_one_local_density_almost_all`).
     - Sentence 2 ("When $M=2$ and $v$ splits or is unramified with $q_v>3$ under the binary splitting condition, the corresponding primitive local mass satisfies $\abs{D-1}\le C q_v^{-2}$") is **fabricated**: neither the split/unramified/$q_v>3$ condition nor "the binary splitting condition" exists in Lean. Actually, in rank $2M$ ($M\ge 1$) for a **local unit $s\in\cO_v^\times$** (`Valued.v s = 1`), diagonalising $\bar B$ shows $\sum_x \psi(t Q_{\bar B}(x)) = \chi_{\F_{q_v}}(t)^{2M}\sum_x\psi(Q_{\bar B}(x)) = S_1$ is independent of $t\in\F_{q_v}^\times$ (`gauss_const`), giving $\abs{N_{\bar s}-q_v^{2M-1}} \le q_v^{M-1}$ (`SC.sharp`) and $\abs{D-1}\le q_v^{-M}+q_v^{-(2M-1)} \le 2q_v^{-M}$ (`coreSharp`, `dens_unit`). Setting $M=2$ gives $\abs{m_v(s)(L_{b,v})-1}\le C q_v^{-2}$ for almost all $v$ and every $s\in\cO_v^\times$ (`lattice_unit`, `oneVecBinaryMass_of`, `one_vec_bound`).
  3. Proof `(c)` cites `\LeanRef{PositivityTheory.Rg.Mass.oneVecBinary}`, which is the global rank-2 Siegel–Weil measure identity, **not** the local density bound; and `P4_S3_a.evidence.md:60` cites wrong line numbers `270-320` of `OneVecBinaryMassOf.lean` instead of the full sharp-count proof.
- **Exact fix**: Rewrite `(c)` statement and proof to reflect `SC.sharp`, `coreSharp`, `dens_unit`, `LocGood.density_standard_lattice`, `lattice_unit`, `oneVecBinaryMass_of`, and `one_vec_bound` accurately; fix proof `(b)` to use the exact `bound_step` induction without $k$; replace `oneVecBinary` in `\Lean` and `\LeanRef` with the true binary local-mass declarations.

### 5. `P4.S3.R10.L1` (`res:P4.S3.R10.L1`) & `rem:P4.S3.R10.internal` — Verdict: `minor`
- **Lean evidence (`PROOF-READ`)**: `GlobalTheory.ThK.Dbl.SiegelWeilStd` (`HypothesesS.lean:11-22`), `SiegelWeilStd_k` (`BaseKnownTheoremsS.lean:13-23`), `UpperTheory.TP.W.GoodK` (`SplitStab.lean:18-25`), `GlobalTheory.Eis.EisValueAt` (`EisValueAtIffEisPoleLE.lean:46-47`); top-level assembly `Fin.siegelWeilStd`, `Fin.siegelWeilStd_k`, `Fin.siegelWeilStd_mid`, `AbsThm`, `CTSplit` checked in `verify_sigs.txt` / `lean_R10.txt`.
- **Findings**:
  1. Signature `(r,s)` clashes with complex variable `s \in \C` in the same paragraph; `\mathrm{thetaMean}` appears in display.
  2. Weakened `GoodK` clause says "odd and unramifiedness conditions at inert places and on $P$" instead of stating explicitly $2\notin\fp_v$, $q_v>3$, $\psi$ unramified at inert $v$, and $\psi$ unramified at $v\in P$.
  3. Proof lines 128–130 scale both `(J_A, J_Y)` by $\delta$; scaling $(J_A, J_Y) \mapsto (\delta J_A, \delta^{-1} J_Y)$ preserves the alternating form $\langle\cdot,\cdot\rangle_W$ and unitary groups literally unchanged without scaling by $\delta^2$.
- **Exact fix**: Write signature `(r_0, s_0)`, replace `\mathrm{thetaMean}` with $I(\Phi)(x)$, spell out the exact `GoodK` inert/$P$ conditions, and use $(\delta J_A, \delta^{-1} J_Y)$ in the proof.

### 6. `P4.S3.R10.L2` (`res:P4.S3.R10.L2`) — Verdict: `minor`
- **Lean evidence (`PROOF-READ`)**: `GlobalTheory.ThK.Dbl.FrameConj`, `frameConj` (`FrameConj.lean:166-291`); `FrameA.exists_arch` (`FrameA.lean:97-151`); `FrameB.exists_loc`, `exists_ad` (`FrameB.lean:77-164`).
- **Findings**: Statement is `EXACT`. In the proof (line 142), writing "$g_w \in \GL_n(\C)$ transporting the Cartan centraliser $\U(J_Y^{\mathrm{dbl}})_{\mathrm{emb}_w}\cap Z(\mathrm{diag}(\theta_w,-\theta_w))$ onto $\U(I_{2n})$" is a dimension/type error: it is $\beta_w = \mathrm{diag}(g_w, g_w)\bigl(\begin{smallmatrix} I_n & T_w/2 \\ I_n & -T_w/2 \end{smallmatrix}\bigr) \in \GL_{2n}(\C)$ that conjugates the Cartan centraliser onto $\U(I_{2n})$. Also clarify $(0,1) \in \A_{F,\infty}\times\A_{F,f}$. Verified block-matrix products by hand.
- **Exact fix**: Correct the archimedean conjugation sentence in the proof and clarify $(0,1)$.

### 7. `P4.S3.R10.L3` (`res:P4.S3.R10.L3`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `SiegelWeilAnisoOf.lean:18-72` (`theta_inj`, `dbl_inj`, `dbl_comm`), `BoxSec.lean:19-69` (`isSec_of`, `polData_kfin`, `boxSec_of`, `boxSecX_of`), `CTSmallCone.lean:39-41` (`PolData`).
- **Findings**:
  1. Part `(b)` describes `PolData(\mathcal B,\mathcal M)` as "the span of pure tensors $f\otimes g$ whose finite factor $g$ is unramified at almost all finite places". By `CTSmallCone.lean:39-41`, `PolData` actually requires the finite-place factor $\varphi = (\varphi_v)_v$ (`φ ∈ SB`, NOT `g`, which clashes with $g\in\U(A)(\A_F)$) to satisfy **$\varphi_v = \varphi_v^0$** (the model's lattice vacuum vector) for cofinally many finite places $v$!
  2. Part `(b)` writes `(W,X)` vs `(X,W)` and "any maximal compact stabiliser $K$" without stating attached to $Y$ (respectively $X$).
  3. **Mathematical error in proof `(a)` (line 166)**: writes $w = g(w'p)$ with $w' = (g^{-1}w)p^{-1}$. Checking $\omega(p)\rho_\psi(u)\Phi = \rho_\psi(up^{-1})\omega(p)\Phi$ shows we need $\rho_\psi(w)\omega(p)S(g)\Phi = \omega(p)S(g)\rho_\psi(g^{-1}wp)\Phi$, so $w' = (g^{-1}w)p$ (equivalently $w = g(w'p^{-1})$), NOT $(g^{-1}w)p^{-1}$! Also line 162 uses Lean dot-notation `\mathrm{dd}.e`.
- **Exact fix**: Fix `PolData` wording (`\varphi_v` equal to the lattice vacuum vector at almost all finite places), `(X,W)` orientation and $K$-attachment in `(b)`, fix $w'=(g^{-1}w)p$ in proof `(a)`, and remove `\mathrm{dd}.e`.

### 8. `P4.S3.R10` (`res:P4.S3.R10`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `SWAniso` (`Hypotheses2.lean:80-87`), `SWAnisoX` (`HypothesesX.lean:22-32`), `SWFull` (`PairsStable.lean:51-59`), `SWFullX` (`BoxSecX.lean:36-46`), `sw_transl`, `siegelWeilAniso_of` (`SiegelWeilAnisoOf.lean:73-136`), `mero_eq`, `contAt_of_sphere`, `IsEisCont.update`, `swFull_of` (`SWFull.lean:13-112`), `swFullX_of` (`NormZeta.lean:16-23`).
- **Findings**:
  1. Part `(b)` says "maximal compact stabiliser $K$ for the first-named variable space in the doubled group" — FALSE for the first case `(A,Y)` (whose doubled group is $\U(Y\oplus -Y)$ attached to the second-named space $Y$!).
  2. Part `(b)(i)` prints camelCase `\mathrm{thetaMean}` in statement; `(a)` inherits signature `s` clash if referenced to `L1`.
  3. Proof `(b)(ii)` overloads symbol $U$ for both `P4.S2.R06`'s domain (possibly omitting $s_0$) and the updated domain $U\cup\{s_0\}$.
- **Exact fix**: State "maximal compact stabiliser $K \le G_2(\A_F)$ attached to $Y$ (respectively to $X$)"; replace `\mathrm{thetaMean}` with $I(\Phi)(x)$; write $U_0$ for `P4.S2.R06`'s domain and $U = U_0 \cup \{s_0\}$ in proof `(b)(ii)`.

### 9. `P4.S3.R11` (`res:P4.S3.R11`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `UpperTheory.Lit.Sw47.weilUnitary` (`FockAnisoFree.lean:12-14`), `GlobalTheory.Published.WeilSiegelFormulaUnitary` (`WeilSiegelFormulaUnitary.lean:56-70`), `siegelFormula_theta_of_schwartz'`, `weilSiegelFormulaUnitary_of_two` (`SiegelFormulaThetaOfSchwartz.lean:41-118`), `absThetaInt_le_contSeminorm`, `integrable_thetaKO`, `LocalNewformFunction.lean:21-80`, `WittDecompSymplInclIsotropicInclAnisotropic.lean:71-145` (`mixS`), `MixSDblDecZero.lean:33-85` (`dblDec`, `mixS_dblDec_zero`), `HeckeFormNSOfHeckeForm.lean:21-23` (`sch`).
- **Findings**:
  1. Printed statement contains raw Lean-style camelCase identifiers `\mathrm{wittIdx}` and `\mathrm{coord}_\varepsilon`, attributes undefined `(\theta_\rho)_\rho` to `P4.S1.R01`, writes $M_{2n\times m}(\A_E)$ alongside $(y,-y)\in M_{m\times 2n}(\A_E)$, and omits noting $\vol([\U(B)])\in(0,\infty)$ (from `P4.S1.R05`(a)).
  2. **Major proof error 1 (`P4_S3_a.tex:228`)**: defines `\Phi_f(z) = \int_{\mathcal G} f(y,-y)\,dy`, omitting the argument $z$ on the right-hand side! The actual map `sch ψ A B ν 𝓖 f z` (`(dblDec A).mixS B ψ ν 𝓖 f z 0`) integrates $\psi\bigl(\frac12\operatorname{Tr}_{\A_E/\A_F}(\xi_0\operatorname{Tr}(z^* J_B y))\bigr)\,f(y+\frac12 z J_A, -y+\frac12 z J_A)$ over $\mathcal G$.
  3. **Major proof error 2 (`P4_S3_a.tex:228`)**: claims `2n < m \implies n+r \le 2n < m`, which is false whenever $r > n$ (e.g. $n=1, m=5, r=2$). The true deduction is $2r \le m \implies 2(n+r) = 2n+2r < 2m \implies n+r < m$.
- **Exact fix**: Remove `\mathrm{wittIdx}` and `\mathrm{coord}_\varepsilon` from statement; align `(\theta_\rho)_\rho` and $M_{m\times 2n}(\A_E)$ cleanly; fix the explicit mixed-model integral formula for `\Phi_f(z)` and fix $2r \le m \implies n+r<m$ in proof `(2)`.

### 10. `P4.S3.R11a` (`res:P4.S3.R11a`) — Verdict: `correct`
- **Lean evidence (`PROOF-READ`)**: `Params.lean:6-115` (`Ranks`, `sExp`, `sExp'`, `wG`, `Fact*`), `DataSpaces.lean:75-165` (`sigYD`, `Spaces`).
- **Findings**: Statement and proof match Lean verbatim; arithmetic verified.

### 11. `P4.S3.R11b` (`res:P4.S3.R11b`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `factHCMono` (`Params.lean:116-124`), `TPar.block`, `Dpar`, `Xpar`, `Centred` (`DataTheta.lean:529-555`), `parA`, `parB`, `tparHC` (`ScalarOnPartsFull.lean:15-35`), `DV.srcPar`, `DV.nuRow` (`DataDIVDefs.lean:59-73`), `entAt_inj`, `goodPar_entAt`, `goodPar_parB`, `Dpar_eq` (`GoodParParBLast.lean:55-174`), `lamRForced` (`HcParameterEAddHalfShiftLeBSucc.lean:166-204`), `lastStep_param` (`LastStepParametersPartitionExtendedByZeros.lean:12-295`), `parChain` (`ThetaChainStepCentredBlockParameters.lean:81-90`), `val_big`, `step_rule` (`ChainParIffStepGap.lean:293-390`).
- **Findings**:
  1. Part `(a)`'s centred-block separation claim applies to all elements of $P(\rho)$, which is false; `TPar.Centred` (`DataTheta.lean:550-555`) applies specifically to $\{u_l(\rho)\}\cup\{v_l(\rho)\}\cup\{-b_i(\rho)\}\cup\bigcup_{q\ne q_0} B(-e_q(\rho), t)$.
  2. Part `(b)` has four errors: (i) $\mathbf S_0', \mathbf S_1'$ shift by **$-\alpha_T(j,\rho)$** and **$-\alpha_S(j,\rho)$** (not $+\alpha_T, +\alpha_S$); (ii) in $(\mathbf S_0',\mathbf S_1')$, the inserted block is **$B(0,t)$** (not $B(-e_{j+1}(\rho)-\frac12, t)$); (iii) `(-\mathrm{HC}^Y_j, -\mathrm{HC}^Y_{j+1})` is ill-typed (it holds for both $(\mathrm{HC}^Y_j, \mathrm{HC}^Y_{j+1})$ and their duals $(\mathbf P^B_j, \mathbf P^B_{j+1})$); (iv) the $j=m$ end-step sentence claims $\mathbf P^B_m(\rho)$ matches $\Xlast$ inside $\Xdef m$, whereas `lamRForced` verifies $\mathbf P^B_m(\rho)$ is a valid positive discrete-series weight on $\Xlast$ and `lastStep_param` compares **$\mathbf P^B_{m-1}(\rho)$** and **$\mathbf P^B_m(\rho)$** via an antitone partition $\nu$ extended by $t$ zeros (`\mathrm{lowK}(\mathbf 1_{n_Y(m-1)},\lambda^{(m-1)})_c = x_3 - \nu_{n_Y(m-1)-1-c}` and `\mathrm{lowK}(\mathbf 1_{r'},\lambda^{(m)})_{c'} = -x_1 - \nu_{r'-1-c'}`).
  3. C.1-reserved letter `a` appears in $B(c,\ell)$ (`0\le a<\ell`) and in `(c)` (`\lambda_j(\rho)_{a+1}`); inconsistent boldface `\mathbf u_l, \mathbf v_l`.
- **Exact fix**: Correct `(a)` separation set, `(b)` shift signs/block/$j=m$ `lastStep_param` statement & proof, eliminate `a` (using $c'$ and $1$-based $i$), unify plain entry font, and cite `lamRForced`, `lastStep_param`, and `parChain`.

### 12. `P4.S3.R11c` (`res:P4.S3.R11c`) — Verdict: `major`
- **Lean evidence (`PROOF-READ`)**: `attChr`, `chrStep`, `chrStep_eq_att`, `CharsOK` (`OrthogonalComplementCharacterisation.lean:15-36, 364-367`); `Com`, `Com.Is` (`ChainParSucc.lean:19-45`); `Twist`, `Twist.Is` (`IsLevMeas.lean:24-41`); `HasInfExp`, `ResEta`, `UnramEverywhere` (`DefsReal.lean:78-100`); `conjPrime_ne_of_mem`, `twist_places` (`ChainTwistPlacesSplitUnramifiedQuotients.lean:38-142`); `D7` (`RhoDetPrimeEqMuTildeMulChiPow.lean:196-222`).
- **Findings**:
  1. Bullet 1 switches from $\sigma_\rho$ to undefined $\theta_\rho$.
  2. Axiom `(2)` says $\mu_j$ restricts to $\chi_{j,P}$ at $P\in P_g$, missing the inverse: `Com.Is.res` (`ChainParSucc.lean:43`) has `(c.chi (j+1) P)⁻¹`, i.e., $\mu_j(y^{(P)}) = \chi_{j,P}(y \bmod P)^{-1}$ (matching `(C6)` of `P6.S3.R01`).
  3. Axiom `(3)` asserts the existence of a global finite-order Hecke twist character $\xi$ attached to $Q$ inside `ChainTw.Twist`, whereas `Twist`/`Twist.Is` contains only finite disjoint sets $P_g', Q$, subgroup $H$, and local characters $\xi_P\ne 1$ on $\F_P^\times$ ($P\in Q$).
- **Exact fix**: Define $\theta_\rho:\A_{E,\infty}\to\C$ extending $\sigma_\rho$; restore $\chi_{j,P}^{-1}$ in `(2)`; restrict `(3)` faithfully to `Twist`/`Twist.Is` (removing global $\xi$); update proof `(iii)` consistently.

### 13. `P4.S3.R11d` (`res:P4.S3.R11d`) — Verdict: `minor`
- **Lean evidence (`PROOF-READ`)**: `nonempty_hFrame`, `nonempty_piBar_and_omg`, `exists_modelChar`, `quadraticChar_product_formula_CM_host` (`eta_product_formula`), `exists_unit_eq_rootOfUnity_mul_conj_phase_one`, `exists_unitary_char_of_open_subgroup_and_hom`, `etaT_exists`, `exists_etaTilde`, `sq_chiPsi`, `exists_chiPsi`, `exists_unitary_mu_zero_characters_of_split_type_primes`, `exists_hecke_trivOn`, `prod_residue_char_norm_one_unit_eq_one`, `delta_exists`, `finite_order_of_inf_eq_one`, `trueDtPack`, `dtTied_true`, `chiD_mem_of`, `chiD_values_and_cc_top`, `isTwist_one`, `IsTwist.mul_twist`, `isTwist_of_isDelta`.
- **Findings**:
  1. Unused symbol $\mathfrak c_K$ in statement preamble.
  2. Part `(a)(ii)` reuses C.1-reserved letter `a` (`a \mapsto ...`) and writes "units prime to $g_\kappa$" where `IsMu0.atg` (`CharHost.lean:63-64`) states the value at global units equal to positive integers prime to $g_\kappa$.
  3. Last sentence of `(a)` says "lie in $\LL$" instead of "lie in $\sigma_{\LL}(\LL)$" (specifically the uniformiser values $\chi_\Psi(\varpi_v)\in\sigma_{\LL}(\LL)^\times$, matching `chiD_mem_of`).
  4. Part `(b)` omits the disjointness hypothesis $p_{de}\notin S$ (respectively $p'_{de}\notin S$) required by `isTwist_of_isDelta` (`IsTwistOfIsDelta.lean:25`).
  5. Proof Step 1 reuses C.1-reserved letter `k` (`k\in E^\times`) and clashes symbol `\delta\in E^\times` with Step 3's order-15 character $\delta$.
- **Exact fix**: Remove $\mathfrak c_K$; fix reserved letters ($z$ for `a`, $\gamma$ for `k`, $\alpha_0$ for $\delta$ in Step 1); refine `(a)` conclusion and `(b)` excluded-prime condition.
