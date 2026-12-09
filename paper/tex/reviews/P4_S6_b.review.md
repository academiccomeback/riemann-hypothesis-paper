# Referee Report: `P4_S6_b` (`P4.S6.R06`–`P4.S6.R09` and `P4.S6.R06.L1`–`L3`)

Targets reviewed:
- TeX body: [P4_S6_b.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S6_b.tex)
- Evidence: [P4_S6_b.evidence.md](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P4_S6_b.evidence.md)
- Blueprint: [results_part4.jsonl](file:///E:/Riemann%20Hypothesis/paper/blueprint/results_part4.jsonl)

---

## STATEMENT AUDIT

Every numbered result in `P4_S6_b.tex` (including split helper lemmas `L1`–`L3`, in file order) was checked against its first `\Lean` root and unfolded definitions in Lean (`sig`/`src`).

| Unit ID | First `\Lean` Root | Verdict | What Differed / Notes |
|---|---|---|---|
| `P4.S6.R06.L1` | `GlobalTheory.CompanionTheory.SmGL.Bernstein.prod₂_detRep_isIrreducible` | **DEVIATION** | Part `(b)` writes "smooth **right-invariant** functions" instead of **right-smooth** functions (functions right-invariant under *some* open subgroup $U\le\GL_{\mathsf a+\mathsf a'}(\mathsf k)$ depending on $F$, per `PositivityTheory.ThK.SplitLoc.indSp`), and reuses C.1/local-convention reserved letters $a>a'\ge 0$ instead of $\mathsf a>\mathsf a'\ge 0$. In `(a)`, $P_{\mathsf a,\mathsf b}\le\GL_{\mathsf a+\mathsf b}(\mathsf k)$ (allowing $\mathsf a=0$ or $\mathsf b=0$, where equality holds rather than strict inclusion $\subset$). |
| `P4.S6.R06.L2` | `GlobalTheory.CompanionTheory.SplitNarrow.ramMaps_of` | **WRONG** | Three mathematical errors in the definition of $(\omega_A(g,h)\Phi)(X)$ vs `GlobalTheory.SplitFlip.omA`: printed $\nu_0(\det g)\,\beta_0(\det h)\,\abs{\det g}_{\mathsf k}^{a/2}\,\abs{\det h}_{\mathsf k}^{-a/2}\,\Phi(g^{\mathsf T}X(h^{-1})^{\mathsf T})$, whereas Lean defines $\nu_0(\det g)^{-1}\,\beta_0(\det h)\,\abs{\det g}_{\mathsf k}^{-(\mathsf a+\mathsf a')/2}\,\abs{\det h}_{\mathsf k}^{-\mathsf a/2}\,\Phi(g^{-1}X(h^{-1})^{\mathsf T})$. Also uses C.1-reserved $a>a'\ge 0$ instead of $\mathsf a>\mathsf a'\ge 0$ throughout a local lemma. |
| `P4.S6.R06.L3` | `PositivityTheory.ThK.SplitDict.split_place_dictionary` | **DEVIATION** | Minor deviations: `(a)` omits specifying conjugation by the fixed split bases for $U(V)(F_v)\cong\GL_a(F_v)$, $U(V')(F_v)\cong\GL_{a'}(F_v)$, $U(W)(F_v)\cong\GL_{a+a'}(F_v)$; `(b)` omits specifying the right-translation action of $U(W)(F_v)\cong\GL_{a+a'}(F_v)$ on $\Pi_v=\mathcal I(\alpha_v,\beta_v)$ and the linear extension of $p_v,p'_v$ to ambient function spaces $F_v^{a(a+a')}\to\C$ used in `FinMaps`. |
| `P4.S6.R06` | `PositivityTheory.BernsteinRamification.Close.finRam` | **EXACT** | Matches `PositivityTheory.ThK.FinRam` (`IsFinAt` + `IsZetaAt` via `shellSum`, `bigP`, `smallP`, `bigZetaIntegral_eq`). |
| `P4.S6.R07` | `PositivityTheory.ThK.kFin_of` | **DEVIATION** | Minor narrowing in `(a)`: `RealMaps`/`IsRealMaps` (and `P4.S6.R01`, `P4.S6.R04`) define $p_\infty,p'_\infty$ as $\C$-linear maps on $\mathcal S((V\otimes W)(F_\infty))$ and $\mathcal S((V'\otimes W)(F_\infty))$ restricting surjectively onto $\Pi_\infty$ from $\mathrm{Pol}(M),\mathrm{Pol}(M')$, whereas `(a)` restricts the domain to $\mathrm{Pol}(M),\mathrm{Pol}(M')$. In `(b)`, spell out $U(W)(F_v)$-compatibility ($p_v(\varphi)=p'_v(\varphi')\implies p_v(\Weil(1,h)\varphi)=p'_v(\Weil'(1,h)\varphi')$). |
| `P4.S6.R08` | `PositivityTheory.BernsteinRamification.Close.kCoinv` | **DEVIATION** | (1) In `(a)`, clauses `(iv)` (global $S_o$ stability under $\Weil'$) and `(v)` (`SoCoinv` at $v_1$) are nested under the arbitrary good-place quantifier "At every finite place $v\notin T\dots$" instead of being stated unconditionally at $v_1$. (2) In `(b)`, `Match` omits fixed finite-part precision across the sequence $\Phi_{\mathsf n},\Phi'_{\mathsf n}$ and $\otimes_\C$. (3) In `(c)`, `SoCont` omits the hypothesis that the **limit** sum also lies in $S_o$, `PolDense` holds for any unitary dual pair datum over good $B$, and `f_0` reuses C.1-reserved $f$. |
| `P4.S6.R09` | `PositivityTheory.Sph.theta_kills_cusp_forms_spherical` | **EXACT** | Part `(b)` matches `PositivityTheory.ThKF.Kills` (`theta_kills_cusp_forms_spherical`) verbatim, and part `(a)` matches `GlobalTheory.ThK.Factor` (`factor_of`) verbatim. |

---

## Baseline Build Check (Before Repair)

Command run:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S6_b.tex" --name P4_S6_b_ref`
- Status: `OK` (`pages=17`, `0` undefined control sequences, `0` multiply defined labels, `39` expected cross-section undefined references, `0` overfull boxes `>10pt`).

---

## Pre-Repair Tallies

- **`blockers_found`**: `1` (`P4.S6.R06.L2`)
- **`majors_found`**: `3` (`P4.S6.R06.L1`, `P4.S6.R08`, `P4.S6.R09`)
- **`wrong_statements_fixed`**: `5` (`1 WRONG` + `4 DEVIATION`)
- **Additional minor / intro issues**: Intro paragraph (`line 7`) calls `S_{o,\tau}` a "subspace" instead of a "subset" and writes `v_1 \notin T = S_0 \cup Q \subset P` (conflating `v_1` with `P` and making `\subseteq` strict); `R06.L3`, `R06`, `R07` have minor polish / notation alignment fixes.

---

## Per-Unit Detailed Review

### Introductory Paragraph ("Local notation at split and arbitrary finite places", line 7)
- **Verdict**: **minor**
- **Findings**:
  1. Writes `v_1 \notin T = S_0 \cup Q \subset P`. In `Chars.IsGood` (`P4.S6.R01`), $T_X = S_0 \cup Q \subseteq P$ (not strict $\subset$), and $v_1 \notin T_X$ is not required to lie in $P$ ($\tau_1:E\to F_{v_1}$ is stored separately in $B$). Write $v_1\notin T=T_X:=S_0\cup Q\subseteq P$ and note $\tau_1$ is independent of $P$.
  2. Writes "$S_{o,\tau}\subseteq\mathcal S((V'\otimes W)(F_v))$ denotes the local full-rank-support **subspace**". In Lean (`Model.SoLoc`), `SoLoc` is a `Set` (not a `Submodule`; sums of functions vanishing under different models $\iota'_\tau$ need not lie in `SoLoc`, only in $\operatorname{span} S_{o,\tau}$). Change to "**subset**".

---

### `P4.S6.R06.L1` (Irreducibility of narrow degenerate parabolic induction)
- **Verdict**: **major**
- **Lean Evidence**: `Imports.lean:16-38` (`prod₂_detRep_isIrreducible`, PROOF-READ); `IsSmoothCharOfCondLE.lean:48-115` (`indIrredNarrow_of`, PROOF-READ); `JacquetInducedTwoCharacters.lean:39-80` (`exists_diagonal_sizeMatrix`, `mackey_maps_proportional`, PROOF-READ); `CellFunctorNonscalarOffdiag.lean:38-63, 285-395` (`offCell_eq_zero`, PROOF-READ); `CellFunctorScalarDiagonal.lean:98-113` (`diag_cell_at_most_one_map`, PROOF-READ); `InducedTwoCharactersNotScalar.lean:141-158` (`not_dichotomy`, PROOF-READ); `FiltrationUniqueSubquotient.lean:53-145` (`filtration_unique_subquotient`, PROOF-READ).
- **Findings**:
  1. **(Statement — DEVIATION / major)**: Part `(b)` defines $\mathcal I(\alpha_0,\beta_0)$ (`SplitLoc.indSp`) using "smooth **right-invariant** functions", which is mathematically wrong (every function on $\GL$ right-invariant under all of $\GL$ is constant). Lean requires existence of an open identity neighbourhood $U\subset\GL_{\mathsf a+\mathsf a'}(\mathsf k)$ (depending on $F$) on which $F$ is right-invariant (**right-smooth**).
  2. **(Statement — C.1 / convention violation)**: Part `(b)` and Proof Step 3 use reserved global letters $a>a'\ge 0$ (`\GL_{a+a'}(\mathsf k)`, `P_{a,a'}(\mathsf k)`, etc.) in a local lemma over an arbitrary $\mathsf k$. Replace with $\mathsf a>\mathsf a'\ge 0$. Also in `(a)`, change $P_{\mathsf a,\mathsf b}\subset\GL_{\mathsf a+\mathsf b}(\mathsf k)$ to $\le$ since $\mathsf a,\mathsf b\in\N$ may be $0$ (`prod₂_detRep_isIrreducible` has no nonzero hypothesis).
  3. **(Proof — Step 1, line 32)**: Falsely says evaluation at $1$ maps $(S_{s_0+1}/S_{s_0})_\rho$ (or quotient) "onto a `1`-dimensional space"; `diag_cell_at_most_one_map` only uses injectivity of identity evaluation into $\C$ (dimension $\le 1$). Also avoid $\psi$ for a second intertwiner (global additive character is $\psi$); use $\ell_1,\ell_2$. Verified exponent $\abs{\mathsf s}_{\mathsf k}^{-(c_{11}c_{12}+c_{22}c_{21})/2}$ on line 36 directly against `CellFunctorNonscalarOffdiag.lean:285-339` (exact).
  4. **Routine `\LeanRef` check**: `exists_diagonal_sizeMatrix`, `diag_cell_at_most_one_map`, `filtration_unique_subquotient` are all genuine routine steps.
- **Required Fix**: Change "smooth right-invariant" to "right-smooth (invariant under right translation by some open subgroup of $\GL_{\mathsf a+\mathsf a'}(\mathsf k)$ depending on $F$)"; replace $a,a'$ with $\mathsf a,\mathsf a'$ in `(b)` and Step 3 (also clarifying $\mathsf a'=0$); remove "onto a `1`-dimensional space" on line 32; rename $\varphi,\psi$ intertwiners to $\ell_1,\ell_2$.

---

### `P4.S6.R06.L2` (Ramified local zeta integrals onto the induced space)
- **Verdict**: **blocker**
- **Lean Evidence**: `GlobalTheory.SplitFlip.omA`, `omB` (`RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:193-200`, PROOF-READ); `ExistsUpperProjectionInverseTranspose.lean:1-751` (`ramMaps_of`, `exists_compact_avg`, `finsum_cells`, `shells_left`, `shells_right`, `integrable_zint`, `exists_bump`, `upperProjection_blockUpper_transpose`, `lowerProjection_blockUpper`, `pRam_mem`, `pRam'_mem`, PROOF-READ); `EventuallyDeepSubset.lean:95-163` (`exists_bound_period`, PROOF-READ); `IsSmoothCharOfCondLE.lean:115-160` (`onto_of_irred`, `ramMaps_of`, PROOF-READ).
- **Findings**:
  1. **(Statement — BLOCKER / WRONG FORMULA, line 51)**: The displayed definition of $\omega_A$ disagrees in **three** places with `GlobalTheory.SplitFlip.omA`:
     - prints $\nu_0(\det g)$ instead of $\nu_0(\det g)^{-1}$;
     - prints $\abs{\det g}_{\mathsf k}^{a/2}$ instead of $\abs{\det g}_{\mathsf k}^{-(\mathsf a+\mathsf a')/2}$;
     - prints $\Phi(g^{\mathsf T}X(h^{-1})^{\mathsf T})$ instead of $\Phi(g^{-1}X(h^{-1})^{\mathsf T})$.
     (Meanwhile $\omega_B$ on line 52 matches `GlobalTheory.SplitFlip.omB`.)
  2. **(Statement — C.1 / convention violation)**: Uses reserved global letters $a>a'\ge 0$ instead of $\mathsf a>\mathsf a'\ge 0$ throughout a local lemma. Also state unimodularity (left and right invariance) of Haar measures $\mu_{\mathsf a},\mu_{\mathsf a'}$.
  3. **(Proof line 71 — wrong right inverse)**: Writes `(h^{-1})^{\mathsf T} X_0^{\mathsf T}` as a right inverse of $X_0 (h^{-1})^{\mathsf T}$. The right inverse is $h^{\mathsf T} X_0^{\mathsf T}$ (since $X_0(h^{-1})^{\mathsf T}\cdot h^{\mathsf T} X_0^{\mathsf T} = X_0 X_0^{\mathsf T} = I_{\mathsf a}$); similarly $h^{-1}Y_0^{\mathsf T}$ is a right inverse of $Y_0 h$.
  4. **(Proof Step 1, lines 80–84 — symbol clash & garbled argument)**: Reuses $\mathsf k$ and $\mathsf k_0,\mathsf k_1,\mathsf k_2\in K_{\mathsf a}$ when $\mathsf k$ denotes the nonarchimedean local field; line 82 is garbled ("$\mathsf k_1^{-1}\mathsf k_0 g \mathsf k_2^{-1}$ or $\mathsf k_0 \mathsf k_1 \varpi^\lambda \mathsf k_2$ has $(i,i)$-entry in $\varpi^{\lambda_i}$ up to $K_a$-multiples on both sides"); line 83 writes $\lambda_i\ge M_0$ and vague "$K_a$-conjugation" instead of showing why $\mathsf x(\delta_{\mathsf u}-I_{\mathsf a})\varpi^\lambda\mathsf y$ and $\mathsf x\varpi^\lambda(\delta_{\mathsf u}-I_{\mathsf a})\mathsf y$ have all entries in $\fp_{\mathsf k}^{M_0}$ (since $\lambda_i>M_0$, $\mathsf x,\mathsf y\in M_{\mathsf a}(\cO_{\mathsf k})$, and $\delta_{\mathsf u}-I_{\mathsf a}$ has single non-zero entry $\mathsf u-1\in\cO_{\mathsf k}$ in slot $(i,i)$). Also clarify on line 93 that $\abs{\det g'}_{\mathsf k}^{(\mathsf a+\mathsf a')/2} d\mu_{\mathsf a'}(g') = \abs{\det g'}_{\mathsf k}^{(\mathsf a-\mathsf a')/2} d\mu_{\mathrm{add}}(g')$ with $(\mathsf a-\mathsf a')/2>0$, so the factor is bounded on compact support.
  5. **(Proof Step 2, lines 100–102 — two wrong algebraic computations)**:
     - On line 100, substituting $g'\mapsto g' D_{\mathsf b}^{-1}$ inside $p'_{\mathrm{ram}}$ extracts $\nu_0(\det D_{\mathsf b})^{-1}\abs{\det D_{\mathsf b}}_{\mathsf k}^{-(\mathsf a+\mathsf a')/2}$ (NOT positive exponents as printed!), which combines with $\alpha_0(\det\mathsf b)\abs{\det\mathsf b}_{\mathsf k}^{\mathsf a'/2}$ via $\alpha_0/\nu_0=\beta_0$ and $\mathsf a'/2-(\mathsf a+\mathsf a')/2=-\mathsf a/2$ to yield $\beta_0(\det D_{\mathsf b})\abs{\det D_{\mathsf b}}_{\mathsf k}^{-\mathsf a/2}$.
     - On line 102, pulling factors out of $\omega_A(g_0,1)$ gives $\nu_0(\det g_0)^{-1}\abs{\det g_0}_{\mathsf k}^{-(\mathsf a+\mathsf a')/2}$ (NOT $\nu_0(\det g_0)\abs{\det g_0}_{\mathsf k}^{a/2}$), which cancels upon substituting $g\mapsto g_0 g$ (not $g_0^{-1}$) using left invariance in `\eqref{eq:shells-lr}`.
  6. **Routine `\LeanRef` check**: `exists_bound_period`, `integrable_zint`, `upperProjection_blockUpper_transpose`, `lowerProjection_blockUpper`, `exists_bump` are all verified routine.
- **Required Fix**: Fix $\omega_A$ formula verbatim; replace $a,a'$ with $\mathsf a,\mathsf a'$; fix right inverse on line 71; rename $K_{\mathsf a}$ elements to $\mathsf x,\mathsf y,\mathsf w$ and fix Step 1 matrix/valuation arguments (lines 80–93); fix both algebraic substitutions in Step 2 (lines 100–102).

---

### `P4.S6.R06.L3` (Split-place linear models and matching quotients)
- **Verdict**: **minor**
- **Lean Evidence**: `PfDict.lean:349-511` (`split_place_dictionary`, `vacuum_image_intertwiner`, `vac_Bar`, PROOF-READ); `SplitFin.lean:33-124` (`core`, PROOF-READ); `SplitCharacterFacts.lean:82-112` (`split_character_facts`, PROOF-READ); `PfDictSec.lean:123-151` (`section_statement`, PROOF-READ); `PfActs.lean:58-166` (`action_uniqueness`, PROOF-READ).
- **Findings**:
  1. **(Statement — minor DEVIATION)**: State in `(a)` that $U(V)(F_v)\cong\GL_a(F_v)$, $U(V')(F_v)\cong\GL_{a'}(F_v)$, $U(W)(F_v)\cong\GL_{a+a'}(F_v)$ hold via conjugation by the split bases; state explicitly in `(b)` how $U(W)(F_v)$ acts on $\Pi_v=\mathcal I(\alpha_v,\beta_v)$ (by right translation $\rho_R$ under the split-basis isomorphism) and that $p_v,p'_v$ extend linearly from $\mathsf S_v,\mathsf S'_v$ to all functions $F_v^{a(a+a')}\to\C$ and $F_v^{a'(a+a')}\to\C$.
  2. **(Proof — lines 119, 121)**: Explain briefly why $(\beta/\alpha)_{v,\tau_v\circ\sigma}=\nu_v$ and $\beta_{v,\tau_v\circ\sigma}=\beta_v^{-1}$ when swapping to $\tau_v\circ\sigma$ on $(V,W)$: at a split place $v$, every element of $F_v^\times$ is a local norm from $(E\otimes_F F_v)^\times\cong F_v^\times\times F_v^\times$, so $\alpha|_{\A_F^\times}=\eta_{E/F}^{a'}$ and $\beta|_{\A_F^\times}=\eta_{E/F}^a$ force $\alpha_{v,\tau_v}\alpha_{v,\tau_v\circ\sigma}=1$ and $\beta_{v,\tau_v}\beta_{v,\tau_v\circ\sigma}=1$. Clarify $\mathsf a=a$, $\mathsf a'=a'$ when invoking `P4.S6.R06.L2`.
  3. **Routine `\LeanRef` check**: `section_statement`, `action_uniqueness`, `split_character_facts` all verified routine.

---

### `P4.S6.R06` (Ramified split places $v\in T$: zeta-integral criterion)
- **Verdict**: **correct** (minor notation alignment in proof line 145)
- **Lean Evidence**: `RamifiedMultiplicityOne.lean:18-20` (`finRam`, PROOF-READ); `FinSplit.lean:31-32` (`FinRam`, STATEMENT-READ); `RamifiedMultiplicityOneOfGeometricFiltration.lean:32-34` (`finRam_of_geo`, PROOF-READ); `WeilTensorModels.lean:448-457` (`IsZetaAt`, STATEMENT-READ); `RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:420-850` (`shellSum`, `bigP`, `smallP`, `bigZetaIntegral_eq`, `smallP_eq`, PROOF-READ).
- **Findings**: Statement matches `FinRam` / `IsZetaAt` completely. In the proof (line 145), specify $\mathsf a=a$, $\mathsf a'=a'$ when invoking `P4.S6.R06.L2`.

---

### `P4.S6.R07` (Local matching)
- **Verdict**: **minor**
- **Lean Evidence**: `FinSplit.lean:37-49` (`kFin_of`, PROOF-READ); `MatchingOfParts.lean:32-44` (`KFin`, `matching_of_parts`, PROOF-READ); `WeilTensorModels.lean:409-418, 458-471, 581-584` (`LocalMatching`, `IsFinMaps`, `FinMaps`, STATEMENT-READ); `AgreeOfLeaves.lean:7-9` (`agree_of_leaves`, PROOF-READ).
- **Findings**:
  1. **(Statement — minor DEVIATION)**: In `(a)`, `p_\infty,p'_\infty` are defined on $\mathcal S((V\otimes W)(F_\infty))$ and $\mathcal S((V'\otimes W)(F_\infty))$ with surjective restrictions from $\mathrm{Pol}(M),\mathrm{Pol}(M')$ (aligning with `RealMaps`, `P4.S6.R01`~(e)(i), and `P4.S6.R04`). In `(b)`, spell out $U(W)(F_v)$-compatibility ($p_v(\varphi)=p'_v(\varphi')\implies p_v(\Weil(1,h)\varphi)=p'_v(\Weil'(1,h)\varphi')$ for all $h\in U(W)(F_v)$) and mention the vacuum indicator requirement for $\iota,\iota'$ at $v\in T$.
  2. **(Proof — lines 158–163)**: Clarify that $T\subseteq P$ and every $v\in P$ splits in $E$, so inert places satisfy $v\notin T$, making the three cases exhaustive and mutually exclusive.

---

### `P4.S6.R08` (Coinvariants at good places; existence and density of matched data)
- **Verdict**: **major**
- **Lean Evidence**: `RamifiedMultiplicityOne.lean:9-14` (`kCoinv`, `soCoinv`, PROOF-READ); `WeilTensorModels.lean:507-513` (`Coinv`, STATEMENT-READ); `CartanConj.lean:80-83` (`SoCoinv`, STATEMENT-READ); `CTSmallCone.lean:28-41, 153-171, 203-209` (`MatchEx`, `WeilConv`, `SoCont`, `PolData`, STATEMENT-READ); `ContinuousFinId.lean:1-269` (`nu_statement`, PROOF-READ); `PfSurj.lean:1-332` (`surjectivity_statement`, PROOF-READ); `SoStatement.lean:1-200` (`so_statement`, `so_stable`, PROOF-READ); `KCoinvOfNarrow.lean`, `SoCoinvOfNarrow.lean` (PROOF-READ); `MatchEx.lean:1-162` (`matchEx_of`, `Partner.Fam.sb`, PROOF-READ); `DenseM.lean`, `DenseG.lean`, `SchwartzFunctionalEqZeroOfDense.lean`, `PolynomialFockDenseArchimedeanSchwartz.lean`, `LatticeBasics/PolDense.lean` (PROOF-READ).
- **Findings**:
  1. **(Statement — DEVIATION / quantifier nesting, lines 170–176)**: Clauses `(iv)` (global stability of $S_o$ under $\Weil'$) and `(v)` (`SoCoinv` at $v_1$) are nested under "At every finite place $v\notin T$ whose underlying rational prime splits completely in $E$:". Pull `(iv)` and `(v)` out from under the arbitrary-$v$ quantifier so they apply unconditionally to $S_o$ and $v_1$.
  2. **(Statement — DEVIATION / `Match` precision, line 180)**: Clarify fixed finite-place factors along the approximating sequence $\Phi_{\mathsf n}=\sum_i\varphi_{i,\infty}^{(\mathsf n)}\otimes\psi_{i,\mathrm{fin}}$, $\Phi'_{\mathsf n}=\sum_{i'}\varphi'_{i',\infty}\vphantom{}^{(\mathsf n)}\otimes\psi'_{i',\mathrm{fin}}$, and $\otimes_\C$.
  3. **(Statement — DEVIATION + C.1 clash in `(c)`, line 186)**: `SoCont` (`CTSmallCone.SoCont` / `P4.S1.R06`~(b)) requires **both** the approximating sequence sums **and** the limit sum $\sum_j\varphi'_{j,\infty}\otimes\psi'_{j,\mathrm{fin}}$ to lie in $S_o$; state this explicitly. Also state `PolDense` for any unitary dual pair datum $(X_0,W_0,M_0,\chi_{X_0},\chi_{W_0},\Weil_0)$ over $B$, and rename $f_0$ to $\phi_0$ (C.1 reserves $f$).
  4. **(Proof Step 1, lines 196–198 — MAJOR mathematical garble)**: "Passing to $\Gal(E/\Q)$-conjugates inside $\cO_E$ shows $\pi_0\in\gamma\cdot\mathfrak P$ for some conjugate with complex conjugation $\sigma$, forcing $\sigma(\mathfrak P)=\mathfrak P$" is mathematically false/garbled. Following `ContinuousFinId.lean:155-196`: fix $w_0\mid\infty$, write $\mathrm{emb}_w=\mathrm{emb}_{w_0}\circ g_w$ ($g_w\in\Gal(E/\Q)$, $g_{w_0}=1$), apply injectivity of $\mathrm{emb}_{w_0}$ to get $\prod_w (g_w(\pi_0))^{M_0\kappa_w}=\prod_w ((g_w\circ\sigma)(\pi_0))^{M_0\kappa_w}\in\mathfrak P$, deduce $(g_w\circ\sigma)(\mathfrak P)=\mathfrak P$ for some $w$ from primality and $\mathfrak P^{\ell_0}=(\pi_0)$, force $g_w\circ\sigma=1$ by free $\Gal(E/\Q)$-action above $v\cap\Z$, hence $\mathrm{emb}_w|_F=\mathrm{emb}_{w_0}|_F$, $w=w_0$, $g_w=1$, and $\sigma=1$, contradicting $[E:F]=2$. Also note $E_{\mathfrak P}\cong F_v$ via $\tau$.
  5. **(Proof Step 2, line 200 — MAJOR formula bug & symbol clash)**: Dropped $z=\nu_0(\mathsf x)\abs{\mathsf x}_{\mathsf k}^{\mathsf d/2}$ multiplying the coset sum $s_2$ ("averaging $\Psi_1$ over cosets ... minus the row-scaling ..."): in `PfSurj.lean:254-300`, the augmentation-equivalent combination is $z s_2 - s_3$, where $s_2$ sums coset row-shifts over $(\mathsf x^{-1}\mathcal B)/\mathcal B$ and $s_3=\omega_B(\operatorname{diag}(1,\dots,\mathsf x,\dots,1),1)\Phi_1$ multiplies row $i$ by $\mathsf x$ with weight $z$. Also rename $B_0\subseteq B$ to $\mathcal B_0\subseteq\mathcal B$ (clash with base datum $B$ and reserved $b$).
  6. **(Proof Step 4 & `(c)`, lines 208–216)**: Line 208: clarify $s_v:\Pi_v\to\mathcal S((V'\otimes W)(F_v))$. Line 210: $\mathsf z_1=\gamma^{-1}\mathsf z$ should be $\mathsf z_1=g^{-1}\mathsf z(h^{-1})^{\mathsf T}$ for $\gamma=(g,h)$, noting `P4.S1.R06.L1` gives global stability via `so_statement`. Line 216: both $(X_0)_w\overline{\theta_w}$ and $i(W_0)_w\overline{\theta'_w}$ are positive definite (`posDef_cartan`), distinguish the trace pairing $T$ from $T_{\mathrm{symp}}$, replace reserved $p_0$ with $\mathsf v_0$, and explain precomposing $\Lambda_0$ with continuous multiplication by $e^{-i\mathcal Q_2}$ (`SchwartzFunctionalEqZeroOfDense.lean:115-157`).
  7. **Routine `\LeanRef` check**: `section_statement`, `exists_section`, `so_statement`, `Partner.Fam.sb`, `posDef_cartan` all verified routine.

---

### `P4.S6.R09` (Theta integrals factor through the local quotients)
- **Verdict**: **major**
- **Lean Evidence**: `ThetaKillsCuspFormsSpherical.lean:19-204` (`killFin3`, `theta_kills_cusp_forms_spherical`, PROOF-READ); `Factor.lean:1-179` (`factor_of`, `vanish`, `so_proj`, PROOF-READ); `Kills0Of.lean:20-53` (`clsV`, `clsV'`, `pure_soK`, PROOF-READ); `WeilConv.lean:58-73` & `DomContinuous.lean:19-42` (`iCont`, `dom_continuous`, PROOF-READ); `TriplePairHolds.lean:21-31` & `SquareIntegrableOfLatticeTorus.lean:44-202` & `SquareIntegrableIntegralHolds.lean:194-258` (`sqInt_of_leaves`, PROOF-READ); `IntegrableOnRight.lean:68-126` (`L2.skew`, PROOF-READ); `KillInf.lean`, `RinfZero.lean`, `FockSecondActionMatrixUnitEq.lean`, `ExistsGreatestProperInvariantSubmoduleOfSide.lean`, `TensMax.lean`, `LocalPoly.lean`, `JoinTriOf.lean`, `TensJoin.lean`, `ArchimedeanEvaluationVector.lean`, `ArchLie.lean`, `SphSplitGeo.lean`, `SphSplitOf.lean`, `HoweInert.lean` (all PROOF-READ).
- **Findings**:
  1. **(Proof — MAJOR Rule W3 / `\LeanRef` violation on line 235)**: Line 235 cites `\cref{res:P4.S1.R05,res:P4.S1.R06}` as establishing BOTH continuity of $h\mapsto I(\Phi)(h)$ on $U(W)(\A_F)$ (`ICont`) and square-integrability of $I(\Phi),I'(\Phi')$ over $\mathcal F_W$ (`SqInt`), delegating the step to `\LeanRef{PositivityTheory.ThKF.clsV, clsV'}`. Reading `Kills0Of.lean:27-38`, `WeilConv.lean:68-73`, and `CloseSph.lean:141-148` reveals that `clsV`/`clsV'` take `(hC : ICont)` and `(hS : SqInt)` as **hypotheses**, and **neither `ICont` nor `SqInt` is proved in `P4.S1.R05` or `P4.S1.R06`** (while `P4.S7.R14` lies *later* in the paper, forbidden by Rule W3). Both `ICont` (`DomContinuous.lean`) and `SqInt` (`SquareIntegrableOfLatticeTorus.lean`) are proved in Lean strictly from Section 1 (`P4.S1.R04`, `R05`, `R06`, and `A.6.3`), independently of Section 7, and must be written out directly in Part `(b)` without hiding them inside `clsV, clsV'`.
  2. **(Proof Case 1, lines 246–248 — incomplete real arguments + symbol clashes)**:
     - Line 246 omits explaining why irreducibility of $\Pi_\infty$ and $(p_\infty,p'_\infty)$ intertwining (`ArchOp`, `ArchLie`, `ArchUniq`, `absMax` / `maxInfP`) force $N_0=\ker p_\infty\cap\mathcal Q$ to be a maximal proper archimedean theta submodule.
     - Line 247 writes $e^{\varsigma X}$ (clashing with character datum $X$); replace with $\gamma(\varsigma)\in U(W)_\infty$ ($\gamma\in\mathcal L_\infty(W)$) and cite right-invariance + `ICont` + `SqInt` for the boundary-free integration by parts (`IntegrableOnRight.lean`).
     - Line 248 writes $P=N_0+\ker\mathcal B$ (clashing with finite-place set $P$), and invokes `A.5.11` for radial maximality and join-irreducibility without summarising the single-place greatest proper submodule / Casimir-polynomial arguments (`ExistsGreatestProperInvariantSubmoduleOfSide.lean`, `LocalPoly.lean`) and the countable-dimension tensor arguments (`TensMax.lean`, `TensJoin.lean`, `FockSecondActionMatrixUnitEq.lean`, `JoinTriOf.lean`). Also clarify $\ker\mathcal B=\mathcal Q$ arises from join-irreducibility since $N_0\ne\mathcal Q$ is proper.
  3. **(Proof Case 2, lines 252–264 — intra-proof symbol clash & spherical split clarification)**:
     - Defines $N_0=\ker p_v\cap\mathcal Q$ on line 252, then reuses $N_0\ge 0$ as the upper index of summation in lines 258, 262–264! Rename the upper summation index to $\mathsf L_0\ge 0$.
     - Clarify on line 255 that inert places automatically satisfy $v\notin T$ (since $T\subseteq P$), and on line 260 that at split unramified places with $\nu_{v,\tau_v}=1$, $K_V$- and $K_W$-averaging combined with `LatSt` (`SphSplitOf.lean:49-174`) produces the spherical generator $s_v=\varphi_v^0$ with scalars $\mathsf c_i=\alpha_v(\det h_i)^{-1}$ (rather than literal $K_W$-invariance of $s_v$).
  4. **(Proof Part `(a)`, lines 270–273 — reversed tensor argument & `S''` mismatch)**:
     - Line 271 says "Because the pure-tensor map ... is injective ..., the vanishing of $\Phi$ in the target space for matching with $0$ gives $\sum p_\infty\otimes\bigotimes p_v=0$", confusing $\Phi$ with the zero partner! In `Factor.lean:124-143`, matching $\Phi$ with $0$ produces a presentation $0=\sum_{j\in I'_0}\varphi'_{j,\infty}\otimes\bigotimes_v\varphi'_{j,v}$ matching $\Phi$'s quotient sum; `tens_eq_map` is applied to **that** presentation of $0$ to force $\sum_j p'_\infty(\varphi'_{j,\infty})\otimes\bigotimes_{v\in S'} p'_v(\varphi'_{j,v})=0$, hence $\sum_i p_\infty(\varphi_{i,\infty})\otimes\bigotimes_{v\in S'} p_v(\varphi_{i,v})=0$.
     - Line 271 names the induced tensor-product map $L$ (clashing with lattices $L_Y$); rename to $\mathcal L$.
     - Line 273 enlarges $S'$ to $S''=S'\cup\{v_1\}$; Lean (`Factor.lean:170-178`) instead splits cleanly into $v_1\in S'$ (where `tens_eq_map` preserves the tensor sum on $S'$) and $v_1\notin S'$ (where $\pi_{v_1}$ leaves every $v\in S'$ untouched while projecting the off-$S'$ vacuum vector to $\pi_{v_1}({\varphi'_{v_1}}^0)\in\operatorname{span} S_{o,v_1}$).
  5. **Routine `\LeanRef` check**: `unimodularity_holds`, `pure_soK`, `pureAct`, `exists_section` are genuinely routine. **`clsV` and `clsV'` are NOT routine when used to hide `ICont` and `SqInt`**, so after proving `ICont` and `SqInt` explicitly in Part `(b)`, either omit `clsV, clsV'` or apply them strictly to package the already-proved properties.
