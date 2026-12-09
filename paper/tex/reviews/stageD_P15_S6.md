# Stage D Audit Report — `P15_S6` (Appendix A.6)

## SUMMARY

- **Target file:** `paper/tex/sections/P15_S6.tex` (Appendix A.6: Real groups and automorphic forms)
- **Entries audited:** 19 total (all 15 entries added on 2 Dec 2026, `res:A.6.12`–`res:A.6.26`, plus 4 pre-existing entries reviewed under Task (iv): `res:A.6.1`, `res:A.6.2`, `res:A.6.7`, `res:A.6.8`).
- **Verdicts:**
  - Task (i) (2-Dec entries, 15 total): **11 `EXACT`**, **4 `REVISED`** (`res:A.6.13`, `res:A.6.18`, `res:A.6.19`, `res:A.6.20`).
  - Task (ii) (`not_written` (3) + Pass 3 request (1)): all 4 omissions **confirmed** (proved from scratch in archive-specific formalisms or already covered).
  - Task (iii) (`P6_S9_b (pass 2)` Item 1 only): **1 new entry appended** at the end of `P15_S6.tex` as **`res:A.6.27`** (`\Origin{C}`, *Poincaré series of integrable discrete-series matrix coefficients*). Items 2 and 3 of `requests_chunk_8.md` belong to Appendix A.5 and were left untouched.
  - Task (iv) (`citations_A6_A11.md` `## STATEMENTS TO REVIEW` + other requests): **3 pre-existing entries revised** (`res:A.6.2`, `res:A.6.7`, `res:A.6.8`); `res:A.6.1`(b) and the remaining requests closed with no edit needed.
  - Task (v): `(none)`.
- **Rules compliance:** All existing `res:A.6.1`–`res:A.6.26` and `rem:A65-ledger` labels, `\Origin` marks, and `\Lean` lines remain intact and in place; `res:A.6.27` was verified free in `reviews/label_index.tsv` and appended strictly at the end. Zero raw non-ASCII bytes in `P15_S6.tex`.
- **Compilation (`build_section.py ... --name P15_S6_stD`):** **OK**, 30 pages, **0 undefined control sequences**, **0 multiply defined labels**, **0 `"Missing character:"` lines**, 1 pre-existing overfull box > 10pt (line 84 of untouched `res:A.6.3`), 0 undefined `A.6` references (all 22 unique external references confirmed in `reviews/label_index.tsv`).

---

## TASK (i): 2-DEC ENTRIES AUDIT

| Label | Verdict | Citing check & notes |
|---|---|---|
| `res:A.6.12` | `EXACT` | Checked Haar existence/uniqueness/transport, modular function $\mu(Eg)=|\det\operatorname{Ad}(g)|^{-1}\mu(E)$ (verified on $ax+b$ and Lie groups), non-degeneracy of $\operatorname{Re}\operatorname{tr}(XY)$ on $\operatorname{Lie}\mathrm{U}(J)$, and unimodularity of $U_J(\mathbb A_F)$ against `GlobalTheory.AdelicPointsUnimod.isMulRightInvariant_adelic`. Citing checks (`P14_S2_c`, `P14_S2_n`, `P6_S8_b`, etc.): clean match. |
| `res:A.6.13` | `REVISED` | Fixed three genuine defects: (1) replaced invalid `(Lusin--Souslin)` invocation in the proof of `(c)` (since $X$ is only second countable Hausdorff, not Polish/Lusin) with the direct $\sigma$-compactness argument showing open sets in second countable LCH $G/H$ have $K_\sigma$ (hence Borel) images in Hausdorff $X$, so $Gx_0$ is Borel and $G/H\to Gx_0$ is a Borel isomorphism; (2) clarified in `(b)` that for $\phi\in L^1(G,\mu)$, $h\mapsto\phi(gh)$ is $\mu_H$-integrable for $\nu$-a.e. $gH$; (3) added uniqueness of $\mu$, outer-integral clarification over $Gx_0$/completion of $\nu$, and the equivalent scaling form ("for every left Haar measure $\mu$ on $G$ there is a unique left Haar measure $\mu_H$ on $H$") in `(c)` to match `PI.VolStabS.weil_orbit_u` and callers `P6_S8_b`, `P8_S5_c`, `P14_S2_c`, `P14_S2_g`. |
| `res:A.6.14` | `EXACT` | Verified countable index, $\sigma$-finite $m_v$, finite $m_v(L_v)$, unconditional convergence of all tail products (including zero-mass and limit-$0$ edge cases), s-finiteness, and Fubini/product evaluation against `PI.VolStabS.RPAbs` and `P8_S5_b` (`res:P8.S5.R24.L8`). |
| `res:A.6.15` | `EXACT` | Verified polar decomposition, restricted roots and multiplicities of $\mathrm{U}(p,q)$ ($\sum m_\alpha=2pq-r$), densities $\mathcal J(X)$ (matched to `CoverHaarIntegration`) and $\delta(H)$, $2\rho(H)\le 2pq\,h_1$, integrability of $\|g\|^{-b}$ for $b>2pq$, volume bound $C(1+t)^r e^{2pq t}$, and double-cover lift. Citing checks (`P6_S8_b`, `P8_S4_g`, `P6_S3`, `P6_S6_g`): clean match. |
| `res:A.6.16` | `EXACT` | Verified Borel fundamental domains, adelic and arithmetic cocompactness/unimodularity of unipotent linear algebraic groups over number fields (automatically connected in char $0$), and compactness of anisotropic tori. Citing checks (`P6_S6_g`, `P8_S2_a`, `P6_S8_c`): clean match. |
| `res:A.6.17` | `EXACT` | Verified Hua's domain $\mathcal B_{p,q}$, transformation law of $\det(1_q-Z^*Z)$, complex Jacobian $\det(CZ+D)^{-(p+q)}$, invariant measure $\det(1_q-Z^*Z)^{-(p+q)}dZ$, anisotropy of $\mathrm{Res}_{E^+/\mathbb Q}\mathrm{U}(1)_{E/E^+}$, Borel–Harish-Chandra finite covolume, and descent to $\mathcal B$ via a torsion-free finite-index subgroup. Citing checks (`P9_S6_d` at `res:P9.S6.R13`, `res:P9.S6.R12a.L8`): clean match. |
| `res:A.6.18` | `REVISED` | Checked against `GlobalTheory.T.sobolev_bound_for_smooth_vectors`, `smooth_vector_automorphic_derivatives`, `Formalism.L2.Theta.normInf`, and `P6_S8_d` (`res:P6.S8.R09.L4`). Clarified two missing statement details: words $\mathbf X=(X_1,\dots,X_l)$ allow $l\ge 0$ (empty word acting as the identity), and $C_x$ is independent of $\Phi$ and $u$ (with $0^0=1$ if $N=0$). |
| `res:A.6.19` | `REVISED` | Checked against `ReciprocityTheory.ChartRestriction.TR.Weyl.WeylStatement` and callers `P6_S4_a`, `P6_S6_a`, `P6_S8_b`. Tightened `(a)` to specify "on a Hilbert (or Banach) space" so finite-dimensionality and unitarisability of irreducible continuous representations of $K=\mathrm{U}(p)\times\mathrm{U}(q)$ hold without an unstated locally-convex completeness caveat. Parts `(b)` and `(c)` (including $\rho_K$ shift and contragredient $-w_0\mu$) are exact. |
| `res:A.6.20` | `REVISED` | Checked parts `(a)`–`(d)`, Casimir formula $\sum \mu_a^2+\sum_{a<b}(\mu_a-\mu_b)$, PBW symmetrisation, and callers `P7_S7_b`, `P7_S7_e`, `P6_S3`, `P6_S8_b`. Added the missing converse existence/uniqueness sentence in `(a)` (for every $\mu\in k^N$ with $\mu_a-\mu_b\in\mathbb N$ for $a<b$ in the same block, there exists a finite-dimensional irreducible $\mathfrak k$-module of highest weight $\mu$, unique up to isomorphism), which `res:P6.S8.R02.L14` (`P6_S8_b`) directly invokes for real weights $\nu\in\mathbb R^{\mathsf n}$. |
| `res:A.6.21` | `EXACT` | Verified extremal projector formula directly on $\mathrm{Sym}^2\mathbb C^2,\mathrm{Sym}^3\mathbb C^2,\mathrm{Sym}^4\mathbb C^2$, checked $h_a-h_b=c_{ab}\ge 1$, binomial normalisation, truncation $T'\ge\dim V$, Lean `adm5` / `ppFac` / `raising_operators_kill_image`, and `P7_S7_e` (`res:P7.S7.R40.L25`). |
| `res:A.6.22` | `EXACT` | Verified tableau formula, $s_\theta(1^N)$, Pieri's rule in $N$ variables, $h_b(1^N)=\binom{b+N-1}{N-1}$, and Macdonald Ch. I (5.12), §3 Example 4, (5.16) (flagged "to verify"). Citing check (`P7_S7_e` at `res:P7.S7.R40.L15`): clean match. |
| `res:A.6.23` | `EXACT` | Verified orthogonality, dichotomy (all inner-product conjugations/inverses checked against `SchurDichotomy` in both linearity conventions), and integrable-coefficient projectors ($\mathsf E^\pi_x\pi(g)\mathsf E^\pi_x=c_x(g)\mathsf E^\pi_x$, matching `discreteSeries_integrableCoefficient_projector`). Citing checks (`P8_S4_g`, `P6_S3`, `P6_S9_b`): clean match. |
| `res:A.6.24` | `EXACT` | Verified Schur's lemma, von Neumann's bicommutant theorem, and Poulsen's lemma on $\mathrm{U}(J_\epsilon)$ (including Lean `BranchingSupport.PoulsenG` and derivation from `res:A.6.2`(a) + `res:A.6.25`(b)). Citing checks (`P6_S9_b`, `P8_S5_f`, `P6_S8_d`): clean match. |
| `res:A.6.25` | `EXACT` | Verified Gårding smoothing and Fréchet convergence, density of $K_\epsilon$-finite vectors in $\mathcal H^\infty$, compact reproduction, and globalisation (`AdmissibleClosure`, `InfinitesimalEquivalence` in `GKGlobalisation`). Citing checks (`P6_S9_b`, `P6_S8_d`, `P8_S5_f`, `P6_S6_g`, `P14_S4_e`): clean match. |
| `res:A.6.26` | `EXACT` | Verified that noncompact gap $|\lambda_a-\lambda_b|\ge 2$ suffices for all exterior powers $F^\pm_j$ ($0\le j\le N$): $\lambda\pm e_I$ stays in the closed dominant chamber $\overline C$, distinct $I$ give distinct infinitesimal characters, and any wall hit is necessarily a compact simple wall ($e_a-e_{a+1}$ with $\epsilon_a=\epsilon_{a+1}$), where the limit of discrete series vanishes; matches `BranchingSupport.ZuckG`, `PI.ZuckTensor.TensorDS`, and callers `P8_S5_f`, `P8_S4_g`. |

---

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

### Task (ii) — `not_written` proposals from `map_A6.json` (3) and Pass 3 request (1)
1. **`P6_S6_g (pass 1) #1` (`not_written` — OMISSION STANDS):** Checked `sections/P6_S6_g.tex` (around `res:P6.S6.R43e.L7`). The explicit exponential decay bound with uniform constants depending only on $n$ is the archive's own proof from scratch (`coef_dec_of_isDS`), not a theorem of the literature in that explicit form; the qualitative literature context is `res:A.6.8`, and the ball volume bound is already in `res:A.6.15`(c) (cited at `P6_S6_g:91`).
2. **`P9_S9_c (pass 1) #2` (`not_written` — OMISSION STANDS):** Checked `sections/P9_S9_c.tex`. The Koecher principle in Part IX's frame-coordinate / flow-line / successive-minimum formalism is proved from scratch (`isModerate`, `freqNonneg`, `mem_SS_of_isModerate`) and cannot be formulated as a self-contained literature theorem in Appendix A.6 without importing Part IX's definitions. The text keeps its Lean pointers.
3. **`P12_S8_h (pass 2) #2` (`not_written` — OMISSION STANDS) & Pass 3 request #1 (`P12_S8_h`, optional PRV + Dirac inequality for unitary $U(\mathsf n)$ core modules — OMISSION STANDS):** Checked `sections/P12_S8_h.tex` (`res:P12.S8.R40.L21`, `res:P12.S8.R40.L22`). The statement is phrased in the archive's bespoke axiomatic `core module` framework (`res:P12.S8.R40.D3`) and proved from scratch (`parthasarathy_rao_varadarajan`, `clifford_highest_weight_vector`, `dirac_inequality_k_types`). `P12_S8_h` already cites both PRV (1967) and Parthasarathy (1972) alongside the Lean proofs; adding a bespoke core-module entry to Appendix A.6 is neither necessary nor classical in that axiomatic form.

### Task (iii) — `P6_S9_b (pass 2)` (`requests_chunk_8.md`, Item 1 only)
- **Item 1 (Poincaré series of integrable $K$-finite discrete-series matrix coefficients are cusp forms) — ADDED as `res:A.6.27` (`\Origin{C}`):**
  - Appended at the end of `P15_S6.tex` (label `res:A.6.27` verified free in `reviews/label_index.tsv`).
  - Part `(a)` states the arithmetic-quotient theorem for connected reductive $\mathbf G/\mathbb Q$ (noting that $L^1(G)$ integrability of discrete-series matrix coefficients forces compact centre of $G$); part `(b)` states the adelic unitary-group version with arbitrary shift $g_1\in\mathbf G(\mathbb A_F)$ and open compact level $K_f$.
  - Verified Lean comparison roots listed on `\Lean{...}`: `UpperTheory.Lit.Cusp.poin_isCuspFun`, `UpperTheory.Lit.Cusp.fibre_integral_eq_zero`.
  - Verified references: Harish-Chandra, *Acta Math.* 116 (1966), 1–111; A. Borel, *Proc. Sympos. Pure Math.* 9, AMS, 1966, 199–210; W. L. Baily and A. Borel, *Ann. of Math.* 84 (1966).
  - **Citing section that can cite `res:A.6.27`:** `sections/P6_S9_b.tex`, in the proof of `res:P6.S9.R06.L18`(a).
- **Items 2 and 3 of `requests_chunk_8.md`:** Belong to Appendix A.5 (explicitly out of scope for A.6); not touched.

### Task (iv) — `## STATEMENTS TO REVIEW` from `citations_A6_A11.md`
1. **`res:A.6.8`(b) (requests of `P6_S6_g`, passes 1–2) — REVISED:** Preserved `\label{res:A.6.8}\Origin{R}` and `\Lean{...}` intact; added a clear line beneath `\Lean{...}` stating that `\Origin{R}` applies to part `(a)` while part `(b)` is proved in full in Part VI (`\cref{res:P6.S6.R43e}`, `\Origin{F}`), and rewrote the proof of `(b)` to cite `\cref{res:P6.S6.R43e}`, `\cref{res:P6.S6.R43e.L15}` (non-vanishing), `\cref{res:P6.S6.R43e.L7}` (weighted integrability), `\cref{res:P6.S6.R43d}` (gap uniqueness), and `\cref{res:A.6.25}(c)` (compact reproduction), while also recording the formalization's alternate route `wuDecayOfGap_of_jsz` replacing `R43d` by `\cref{res:A.6.4}`.
2. **`res:A.6.7`(b) (request of `P6_S5_a`, passes 1–2) — REVISED:** Appended one concise classical sentence to `(b)` (and a one-line Fubini justification to its proof) giving the unfolding Schur-orthogonality identity $\dim W\int_X\overline{\langle a,f_1(x)\rangle}\,\langle a',f_2(x)\rangle\,dx=\langle a',a\rangle\int_X\langle f_1(x),f_2(x)\rangle\,dx$ for $f_1,f_2\in L^2(X,W)$ with $f_i(xk)=\rho(k)^{-1}f_i(x)$ on a $\sigma$-finite measure space with measurable measure-preserving right $K$-action, matching `res:P6.S5.R05`(i) (`sections/P6_S5_a.tex`) and `GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients`.
3. **`res:A.6.2`(a) (optional request of `P6_S8_d`) — REVISED:** Added parenthetical cross-reference `(and in $\mathcal H^\infty$ for its Fr\'echet topology, \cref{res:A.6.25}(b))` right after `dense in $\mathcal H$`.
4. **`res:A.6.1`(b) (requests of `P8_S5_f`, `P8_S5_g`) — NO CHANGE (CLOSED):** The printed statement already reads "with multiplicity one: exactly one irreducible $K_\epsilon$-invariant subspace of $\sigma_{\epsilon,\lambda}$ has highest weight $\Lambda$."
5. **Other requests seen (`P6_S8_b`, `P6_S8_c`, `P9_S6_d`) — NO CHANGE (CLOSED):** `res:A.6.2`(a) + `res:A.6.25`(b) cover `P6_S8_b`; `rem:A65-ledger` already points to `P6_S8_c`'s lemmas; `res:A.6.17` already supplies `P9_S6_d` (c), (d).

---

## TASK (v): EXTRA UNCHECKED STATEMENTS

(none)

---

## CHANGED OR ADDED RESULTS

res:A.6.2
res:A.6.7
res:A.6.8
res:A.6.13
res:A.6.18
res:A.6.19
res:A.6.20
res:A.6.27
