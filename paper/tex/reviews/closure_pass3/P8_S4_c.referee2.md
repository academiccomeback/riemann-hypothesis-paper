# Pass 2 Referee Report: P8_S4_c

Verdict: **REPAIRED** (found 1 major undefined term + hidden real-argument pointers in `res:P8.S4.R21.L21`, 1 typo $\operatorname{Ad}_{n^{-1}h^{-1}}$ in `res:P8.S4.R21.L22`, and real arguments compressed behind `\LeanRef` pointers in `L22`, `L24`, `L25`, `L26`; all repaired in `P8_S4_c.tex`).
Build (`P8_S4_c_g`): OK, 35 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt), 4 undefined cross-file references (`res:P8.S4.R12` x2, `res:P2.S4.R01b`, `res:P8.S4.R16.L4`).

## STATEMENT AUDIT

Checked all Pass 2 added/changed results in `P8_S4_c.closure.md` and verified no other numbered result in `P8_S4_c.tex` was added or modified in Pass 2. Label uniqueness verified against `label_index.tsv`.

| Label | First Lean root (`\Lean`) | Verdict (initial -> post-repair) | Faults checked (a)--(e) & notes |
|---|---|---|---|
| `res:P8.S4.R21.L20` | `Formalism.FourierDecayAlt.P5.Kfp.diagonal_transfer_action` (with `qdet_symm`, `geom_package`) | **EXACT** | (a)--(e) clean. Unfolds $W\cap\{g^{-1}z,z'\}^\perp$, $\mathcal C(w)^\ast=\mathcal C(\bar w)$, and $(\mathcal G^{-1}\mathbb T^X_{22}(Y)\Phi)(c,g)=\Phi(c,g)\circ\mathcal C(Y+\frac{\mathsf k-2}{2})$. |
| `res:P8.S4.R21.L21` | `Formalism.FourierDecayAlt.P.spectral_two_by_two` (originally `P.normal_form_actual`) | **DEVIATION -> EXACT** | Initial fault (e) + pointer hiding: second sentence stated an undefined "full normal form of $\mathbf Q^X(Y)$" and hid `P.actual_start` (`dom=259`) and `P.theorem_S_ring` (`dom=318`) behind `\LeanRef` pointers, even though `Theorem P` (`L4`(f)) takes a start datum as a hypothesis and `L8` uses only $\mathbf Q^X_{22}(Y)=\mathcal G\kappa(\rho\mapsto\Xi_\rho(Y))$ (`P.spectral_two_by_two` / `Q.RadialDecompositionSpectral`). Removed the undefined second sentence and adjusted `\Lean` line to `P.spectral_two_by_two` and its components. |
| `res:P8.S4.R21.L22` | `Formalism.FourierDecayAlt.P.bessel_integral_domain` (with `WeakDominationMajorants.Asm.nnMaj`) | **DEVIATION -> EXACT** | Initial minor statement typo: wrote $L_{\operatorname{Ad}_{n^{-1}h^{-1}}(u)}$ instead of $L_{\operatorname{Ad}_{h^{-1}n^{-1}}(u)}$ for the left shift by $h^{-1}n^{-1}=(nh)^{-1}$ in $h^{-1}n^{-1}gn'h'$. Repaired in `P8_S4_c.tex`. |
| `res:P8.S4.R21.L23` | `Formalism.FourierDecayAlt.P5.HerA.pairAt_t_adj_cpt'` | **EXACT** | (a)--(e) clean. Exact match to `pairAt_t_adj_cpt'`. |
| `res:P8.S4.R21.L24` | `Formalism.FourierDecayAlt.P.level_transport_hermitian` | **EXACT** | (a)--(e) clean. Existence of transported data, $\mathsf T$, $\kappa_0>0$ satisfying `L14`(i)--(iv). |
| `res:P8.S4.R21.L25` | `Formalism.FourierDecayAlt.P5.HerD.hermitian_level_zero_positive_rank` | **EXACT** | (a)--(e) clean. Level-0 square integrability of $u_e$ and $(\mathbb R_0(\mathbf w)u)_e$ for $u\in K_0^{\mathcal I}$, $\mathsf r\ge 1$. |
| `res:P8.S4.R21.L26` | `Formalism.FourierDecayAlt.P.CutSE.expansion_l2_of_open_estimates` | **EXACT** | (a)--(e) clean. Derivative expansion of $\mathcal P^{\mathbf w}_0$ with Fourier decay bounds on $\mathrm{Dens}(u_\nu,v_\nu;c)$ and $E_\nu$. |

## PROOF AND POINTER CHECK

1. **`res:P8.S4.R21.L21` proof (MAJOR, repaired)**:
   - Clarified $g$-dependence of $B_1,\dots,B_{\mathsf k-1}$, $e'$, $S_\sigma(g)$, $\Pi_\sigma(g)$ and explained the `vanish_match` step explicitly (left-$H_z$-equivariance converts $\mathcal G^{-1}\mathbb T^X_{22}(Y)(P'_\sigma\Phi)(c,g)v$ into the left Capelli determinant of $d\pi$ along $B_1,\dots,B_{\mathsf k-1}$, restricting non-zero eigenvalues to $\sigma$ interlacing $\upsilon$).
   - Removed the improper `\LeanRef` hiding of `P.actual_start` (`dom=259`), `P.theorem_S_ring` (`dom=318`) and `P.normal_form_actual`; noted plainly that $\mathbf Q^X_{22}(Y)=\mathcal G\kappa(\rho\mapsto\Xi_\rho(Y))$ is all that `L8` uses.
2. **`res:P8.S4.R21.L22` proof (MAJOR, repaired)**:
   - `Asm.orbit3` (`Orb.orbit`, `dom=119`, `Orb.both_bd`, `dom=81`) and `NInt.lint_gN_fin` (`dom=20`) were cited only via `\LeanRef` without writing the mathematical arguments. Expanded both with the real arguments from `LUFactorOrbitBounds.lean`: (i) Cramer's rule / Gaussian elimination on leading $l\times l$ minors and the Gram matrix of $n^{-1}gn'$ (and $g\mapsto g^{-1}$) using uniform lower bounds on $\Delta_l(g)$ and $\widehat{\mathcal G}(g)$ on $\mathcal K_1\subseteq G\cap\Omega^+$; (ii) induction on $\mathsf r$ decomposing $\mathcal N_{\mathsf r}$ via the Heisenberg-type step of $e_{{\mathsf r}-1}$ and $\mathcal N_{{\mathsf r}-1}$ with the splitting bound $g_{\mathcal N}(n_1n_2)^{-\beta}\le C'(1+\norm{n_1})^{-\beta/\mathsf r}g_{\mathcal N}(n_2)^{-\beta}$.
3. **`res:P8.S4.R21.L24` proof (MINOR, repaired)**:
   - Added the mathematical mechanism of `SFG.radial_proper` (`dom=20`): bounding $\mathcal G(\gamma)\ge\delta>0$ and $n^{-1}w_0(c_j)\iota(\gamma)n'$ forces the rank-$1$ unipotent coordinates of $n,n'$ and $\gamma\in G^{(j+1)}$ to remain bounded via minor/Gaussian elimination in the rank-$1$ block.
4. **`res:P8.S4.R21.L25` proof (MINOR, repaired)**:
   - Added the real argument behind `HerC.radial_transform_square_integrable` (`rb_pairAt`, `LevelZeroFormIntegrableCompact.lean`): parameterising the $G_{\mathsf r}$-integral $[\Phi,\Phi](c')$ via the smooth section $\zeta\mapsto s(\zeta)$ cancels $\prod|c'_l|^{-2}$ against the radial factors of $\mathrm{res}_{\mathsf r}$ and integrates the rapid decay of $\mathcal J\phi$ over $(c',\zeta)$. Also stated the integration-by-parts mechanism of `JCx2.rma_main` (`dom=34`).
5. **`res:P8.S4.R21.L26` proof (MINOR, repaired)**:
   - Clarified Step 3 (`radDecay_of_spec`, `dom=75`): $E_0(\mathrm e_{-s}(c_0))=-s\,c_0\,\mathrm e_{-s}(c_0)$ and $\bar E_0(\mathrm e_{-s}(c_0))=\bar s\,\bar c_0\,\mathrm e_{-s}(c_0)$ convert $s,\bar s$ factors into $c_0^{-1}E_0,\bar c_0^{-1}\bar E_0$, which transfer via the spectral operators to $G$-invariant differential operators on $\phi$ preserving admissible Schwartz decay.
6. **All other checks**: `L20`, `L23`, and updated proofs in `L7`, `L8`, `L9`(ii), `L10`, `L14`, `L15`, `L16`(b) verified sound with valid `\cref` targets and complete removal of `res:P8.S4.R21.ledger`.
