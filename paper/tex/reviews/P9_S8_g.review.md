# Referee Report: `P9_S8_g` (Part IX, Section 8, Chunk 7 of 8)

- **Reviewed files**:
  - `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_g.tex` (lines 1--374)
  - `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_g.evidence.md` (lines 1--157)
- **Units covered (in file order of `results_part9.jsonl`)**: `P9.S8.R17` (lines 106), `P9.S8.R17a` (line 107), `P9.S8.R22` (line 108), plus split helper lemmas `P9.S8.R17.L1`, `P9.S8.R17.L2`, `P9.S8.R17.L3`, `P9.S8.R17a.L1`, `P9.S8.R22.L1` (8 numbered results total).
- **Pre-repair build**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_g.tex" --name P9_S8_g_ref` -> `OK  P9_S8_g_ref  pages=15 | undefined references (expected for other sections): 54 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 8pt)`.
- **Pre-repair Lean name check**: All 54 `\Lean` names resolved (`0` missing). Out of 84 `\LeanRef` occurrences (83 unique), **2 failed to resolve**: `GlobalTheory.ShortIntegers.inner_realCoords_one_neg_one_eq_trace` and `GlobalTheory.ShortIntegers.norm_sq_realCoords_eq_sum_norm_sq` (line 42).

---

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `P9.S8.R17.L1` | `GlobalTheory.exists_short_independent_integers` | `EXACT` | Parts (i)--(ii) match `exists_short_independent_integers` and `exists_short_generators_of_short_spanning_family` / `exists_isShortGen_of_short_span` in all quantifiers, constants, and edge cases (`r_L = 0`, `N_{\mathrm{gen}} \le 2 d_Y r_L`, `\Lambda \ge 1`); in Lean `rkK L = dim_{F_Y} V` because `s \subseteq L` spans `V` over `F_Y`. (Proof has 2 broken `\LeanRef`s and C.1 clashes; see per-unit review.) |
| `P9.S8.R17.L2` | `GlobalTheory.T.exists_good_cover_at_minimal_level` | `DEVIATION` | (1) Cites only `\cref{res:A.9.2,res:A.9.3,res:A.9.10}` as packaged in `\cref{res:P9.S8.R09}`, whereas Lean assumes full `GlobalTheory.CovTop.PublishedHodgeBundleTheorems` (28 published fields spanning `\cref{res:A.4.1}`--\cref{res:A.10.6}; `R09` only gives `GoodChernWeil` / `\cref{res:A.9.10}`). (2) Part (a) uses undefined `\Pi_{a'}` and `\varpi(a', n_{\mathrm{col}})` and reuses C.1-reserved `a'`. (3) Omits `(with \log 0 := 0)` edge case for `N_{\mathrm{gen}} = 0` in `\log N_{\mathrm{gen}} \le C X_b^3` (`ShortGeneratorNormComparison.lean:87-88`). (4) Part (b) does not specify uniformity of `c_1` in `FlatExistsAt` (`c_1 \in \R` across components) or central weight `-8m_0` (`\mathrm{wt}(0,-4m_0)`) of `t_1`. |
| `P9.S8.R17.L3` | `GlobalTheory.CovGminTop.exists_short_eigen` | `DEVIATION` | (1) Adds spurious assumption `"V a finite-dimensional F_Y-vector space"` not present in `exists_short_eigen` (`MinimalGenusBound.lean:53`). (2) Leaves `"conjugation-symmetric"` and `"Gram frame"` informal instead of explicitly stating `N_{\bar\sigma}(v) = N_\sigma(v)` (`\forall \sigma, v`) together with the Gram-frame hypothesis giving finite-sum triangle inequality (`norm_sum_le_of_gram`). |
| `P9.S8.R17` | `GlobalTheory.CovHt.ShortAlt` | `WRONG` | (1) **Blocker** (from Conventions L8): `\eta_{\mathrm{Hodge}}` has inverted sign (`1` on `<p_j`, `0` on `\ge p_j` instead of `0` on `<p_j`, `-1` on `\ge p_j`), inverting `u'_1 := u_1 - 3r\eta_{\mathrm{Hodge}}` and falsifying `\rho_B(u_1)` and `\zeta(u_1)` in (a). (2) Wrong & incomplete definition of quotient weight `u_1` on L132: omits anchor `(u_1)_{\tau, k-2} = 0`, omits `+2` on non-jump gaps `\ell+1 \neq p_j`, and prints threshold shift `c_0+2r` instead of `-c_0-(2r-2)` inside the floor (`IsDiv`). (3) Omits the `Closed FamHyp` quantification (`\exists \eps_1>0, \forall \eps\in(0,\eps_1], \exists \mathbf{K}` for `\mathbf{K}`-large admissible families at `C_H`) and compatibility-tied points (`RowsTAlt`); prints arbitrary `\eps > 0` and cites `R09` alone for `PublishedHodgeBundleTheorems` and `R04`/`R21` instead of `R04a, R04b, R05, R09, R09a, R10`. |
| `P9.S8.R17a.L1` | `GlobalTheory.CovTop.SizeRows.exists_isDiv` | `DEVIATION` | (1) **Blocker** (from Conventions L8): inverted `\eta_{\mathrm{Hodge}}` directly contradicts the statement's parenthetical `(so u'_{1,\tau,a}-u'_{1,\tau,l} = u_{1,\tau,a}-u_{1,\tau,l}-3r for a<p_j\le l)`. (2) Reuses C.1-reserved letters `a` and `\tilde b` throughout statement and proof; repeats redundant `"whenever 0<w_\tau"` in (iii); omits `\Int.ediv` integer-floor clarification and `\rho_B(u)=1` at `\operatorname{vd}(u)=0`. |
| `P9.S8.R17a` | `GlobalTheory.CovTop.Sizes.hostN_alt` | `WRONG` | (1) **Blocker** (from Conventions L8): inverted `\eta_{\mathrm{Hodge}}` falsifies `u'_1`, `\rho_B(u_1)`, `\zeta(u_1)`, and `u_M := u_{\mathrm{wt}} - c_0\eta_{\mathrm{Hodge}}` in (b), (c), (e). (2) L243 falsely defines `u_{\mathrm{wt}}^{\mathrm{run}}(s)` as `"the s-th iterate of the quotient-weight recurrence"` instead of `\kappa_{\mathrm{tan}} + u_2 + (d_{\mathrm{Fl}}+s)u_1` (`WtPar.wt`), L259 uses undefined `\mathrm{rem}(u_1)` (`r_{\mathrm{rem}}`), and L253 uses undefined `e \ge 4` (`e := \floor{3\Lx/\log 3}_+ \ge 4`). (3) Omits `Closed FamHyp` quantification (`HostNAlt`, `LiftWeightNumerator`, `SizeAt`, `AnchorCondition`, `size_bounds_for_family_alt`) and compatibility-tied points; cites `R04` instead of `R04a, R04b` (and fails to cite `R03, R09a, R10`). |
| `P9.S8.R22.L1` | `GlobalTheory.CovTop.FlatVal.flat_val_alt` | `DEVIATION` | (1) Omits classical hypothesis `AbelianDeRham` (`\cref{res:A.9.7}`, required by `flat_root_twist`). (2) L285 wrongly defines `\mathcal{B}_Y` as `"primes dividing Q_S q d g_0 g_1\cdot 15"` instead of primes dividing `2 d \abs{\operatorname{disc}(E)} M_Y` (`BadLog.dvd_of_mem_badPrimes` proves primes in `\mathcal{B}_Y` divide `Q_S q d g_0 g_1\cdot 15`). (3) Writes `(u_{\mathrm{wt}}, n_{\mathrm{wt}})` `"with n_{\mathrm{wt}} even"`, clashing with global `u_{\mathrm{wt}}` and C.1-reserved `n` and adding a spurious evenness hypothesis (`flat_root_twist` takes arbitrary `(u, n) \in (\Z^r)^{\Phi_H} \times \Z` via `wtOf`, whose central weight `2n` is automatically even). Clarify `GoodW` (global goodness). |
| `P9.S8.R22` | `GlobalTheory.FlatSplit.flat_alt_alt` | `WRONG` | (1) **Blocker** (from Conventions L8): inverted `\eta_{\mathrm{Hodge}}` falsifies both `S_{\kappa_j-c_0\eta_{\mathrm{Hodge}}}(Y)` and `u_M := u_{\mathrm{wt}} - c_0\eta_{\mathrm{Hodge}}`. (2) Omits `PublishedHodgeBundleTheorems` (`\cref{res:A.9.7}` / `\cref{res:P9.S8.R09}`) needed in (a) (`flat_at_of_split_covering`) and (b) (`flat_alt_alt`), and omits the `Closed FamHyp` quantification of (b) (`FlatnessCondition`), writing arbitrary `\eps \in (0, 1/52)` without `\eps_1, \mathbf{K}`. (3) Does not clarify Borel central weight `\floor{n_V/2}` on `S_{\kappa_j - c_0\eta_{\mathrm{Hodge}}}(Y)`. |

---

## Global Conventions (`P9_S8_g.tex`, lines 3--12)

### Verdict: **BLOCKER** (plus minor notation/citation issues)

1. **BLOCKER — Inverted sign of $\eta_{\mathrm{Hodge}}$ (line 8)**:
   - *Text*: `"let \eta_{\mathrm{Hodge}} be the Hodge shift equal to 1 on indices < p_j and 0 on indices \ge p_j, put u' := u - 3r\,\eta_{\mathrm{Hodge}}"` and line 12 `"u_M := u_{\mathrm{wt}} - c_0\,\eta_{\mathrm{Hodge}}"`.
   - *Lean evidence*: `GlobalTheory.CompHt.hodgeWt` / `barWt` (`AevalEqZeroOfMemConeIdeal.lean:342`, `P9_S8_a.tex:44`, `P9_S8_e.tex:5,112`), `GlobalTheory.MeanTop.Wts.u'` (`DividedWeightUnique.lean:44`: `if i < W.p then W.u1 τ i else W.u1 τ i + 3 * N`), and `GlobalTheory.CompHt.uPrime` (`IsHomogeneousCompIdeal.lean:111`: `u - (3 * r) • hodgeWt Dw`), as well as `WtPar.uMinus` (`BarCompSubsetClosure.lean:102`). In Lean, `(hodgeWt)_{\tau,\ell}` equals `0` for `\ell < p_j` and `-1` for `\ell \ge p_j`! Consequently `u' = u - 3r\,\eta_{\mathrm{Hodge}}` satisfies `u'_{\tau,\ell} = u_{\tau,\ell}` (`\ell < p_j`) and `u_{\tau,\ell} + 3r` (`\ell \ge p_j`), so `u'_{\tau,\ell_1} - u'_{\tau,\ell_2} = u_{\tau,\ell_1} - u_{\tau,\ell_2} - 3r` for `\ell_1 < p_j \le \ell_2`, shrinking cross-signature gaps (`\rho_B(u) \ge 0`), whereas the TeX's sign shifts indices `< p_j` down by `3r` and makes `u_{M,\tau,p_j-1} - u_{M,\tau,p_j}` *decrease* by `c_0` instead of increasing by `c_0`!
   - *Exact fix*: Define `(\eta_{\mathrm{Hodge}})_{\tau,\ell} := 0` for `\ell < p_j` and `-1` for `\ell \ge p_j` (matching `h_{\mathrm{wt}}` in `\cref{res:P9.S8.R01}` and `\eta` in `\cref{res:P9.S8.R08}`), spell out `u'_{\tau,\ell}` and `u_{M,\tau,\ell}` coordinatewise, and specify `\rho_B(u) := 1` if `\operatorname{vd}(u) = 0`.
2. **Minor (C.1 letter clash & missing conventions, lines 4--12)**:
   - Line 4 cites `\cref{res:P3.S4.R04}` (Explicit values) for parameters `P_* = C_P(fr\Lx)^{e_P}`, `D_p = f\binom{r}{2}`, which are defined in the parameter/block-length records `\cref{res:P3.S4.R04a,res:P3.S4.R04b}`; cite `R04a,R04b`.
   - Line 8 binds `0 \le a < \ell < r` in `\operatorname{vd}(u)`, reusing reserved global `a` (C.1). Replace with `0 \le \ell_1 < \ell_2 < r`.
   - Line 8 writes `e_{\rho,j}` without pointing out `e_{\tau,j}` under `\Phi_H \simeq \Pl` (`tauPl_bijective`), used in `R17a` proof L274.
   - Line 12 needs explicit conventions for Borel weight pairs `(\lambda, \mathsf{n}) \in (\Z^r)^{\Phi_H} \times \Z` (`\mathrm{wt}(\lambda, \mathsf{n})`, central weight `2\mathsf{n}`), `S_w(Y) := S_{\mathrm{wt}(w,0)}(Y)`, `S_{\kappa_j - c_0\eta_{\mathrm{Hodge}}}(Y)` having weight `\mathrm{wt}(\lambda_0(\kappa_j) - c_0\eta_{\mathrm{Hodge}}, \floor{n_V/2})`, `2\widehat{\deg}\,S_G(Y) = \rk\,S_G(Y)\cdot\mu(S_G(Y))` (`degW_eq`), the tangent weight `\kappa_{\mathrm{tan}}` (`FlagTan.kap` at `ExistsUniqueIsTanFrameOfIsEmpty.lean:276`), `T_1 := T + d_{\mathrm{Fl}} + 1`, remainder weight `r_{\mathrm{rem}}`, `u_2 := u_1 + r_{\mathrm{rem}}`, and `u_{\mathrm{wt}}^{\mathrm{run}}(s) := \kappa_{\mathrm{tan}} + u_2 + (d_{\mathrm{Fl}} + s)u_1` (`WtPar.wt`).

---

## Per-Unit Reviews

### 1. `P9.S8.R17.L1` (Short $\Z$-spanning families from short $F_Y$-spanning sets)
- **Verdict**: **MAJOR**
- **Lean evidence**: PROOF-READ `ExistsShortIndependentIntegers.lean:36-192`, `ExistsShortGeneratorsOfShortSpanningFamily.lean:13-153`; STATEMENT-READ `ExistsShortGeneratorsOfShortSpanningFamilyStatement.lean:7-9`, `IsHomogeneousCompIdeal.lean:72-79`, `FinrankMulDiscrRpowLeSumSqOfMemTraceDual.lean:141-148`, `Transference.lean:168-174`.
- **Findings**:
  1. **MAJOR — Broken `\LeanRef`s (line 42)**: `\LeanRef{GlobalTheory.ShortIntegers.inner_realCoords_one_neg_one_eq_trace}` and `\LeanRef{GlobalTheory.ShortIntegers.norm_sq_realCoords_eq_sum_norm_sq}` do NOT exist in Lean. In `ExistsShortIndependentIntegers.lean:44,61`, the declarations are `private lemma`s inside `namespace GlobalTheory`: `GlobalTheory.inner_realCoords_one_neg_one_eq_trace` and `GlobalTheory.norm_sq_realCoords_eq_sum_norm_sq` (no `ShortIntegers.` subnamespace).
  2. **Minor — C.1 letter clashes in proof (lines 56, 60)**: Line 56 writes `\{q\} := q - \floor{q}` (reusing reserved global `q`), and line 60 writes `(b_1,\dots,b_{r'})` / `b_h` / `r'` (reusing reserved globals `b` and `r'`). Also on line 42--44 clarify why `\abs{\sigma(\omega_\nu)}^2 \le \sum_{\sigma'} \abs{\sigma'(\omega_\nu)}^2 = \norm{\varphi(\omega_\nu)}_2^2` and note `d_Y \ge 1` in `d_Y \abs{\Delta_Y}^{-2/d_Y} \ge \abs{\Delta_Y}^{-2/d_Y}`.
- **Exact fix**: Replace the two line-42 `\LeanRef`s (and `.evidence.md` items 1--2, line 22) with `GlobalTheory.inner_realCoords_one_neg_one_eq_trace` and `GlobalTheory.norm_sq_realCoords_eq_sum_norm_sq`; rename `q` -> `\theta` in `\{\theta\} := \theta - \floor{\theta}`, rename `(b_1,\dots,b_{r'})`, `b_h`, `r'` -> `(\mathsf{e}_1,\dots,\mathsf{e}_{s_0})`, `\mathsf{e}_h`, `s_0`; add one phrase noting `\abs{\sigma(\omega_\nu)}^2 \le \norm{\varphi(\omega_\nu)}_2^2` and `d_Y \ge 1`.

### 2. `P9.S8.R17.L2` (Short generators at minimal level and under twisting)
- **Verdict**: **MAJOR** (due to statement `DEVIATION`s; proof structure follows `ShortGeneratorNormComparison.lean`, `ExistsGoodCoverAtMinimalLevel.lean`, `CoveringDomainLatticeRegularity.lean`)
- **Lean evidence**: PROOF-READ `ExistsGoodCoverAtMinimalLevel.lean:20-57`, `ShortGeneratorNormComparison.lean:23-102`, `ShortSpanCompositionClosed.lean:24-155`, `CoveringDomainLatticeRegularity.lean:69-75,91-92`, `PolynomialCoefficientEmbeddingNormLeOfL1Bound.lean:188-471`; STATEMENT-READ `PublishedHodgeBundleTheorems` (`ToKnownTheoremsOf.lean:7-35`), `IntegralCuspSlopePowerBound.lean:100-150`, and helpers cited in `P9_S8_g.evidence.md`.
- **Findings**:
  1. **Statement deviations (lines 65, 71--78)**:
     - Line 65 attributes `PublishedHodgeBundleTheorems` only to `(\cref{res:A.9.2,res:A.9.3,res:A.9.10} as packaged in \cref{res:P9.S8.R09})`, omitting the other published inputs (`\cref{res:A.4.1,res:A.8.7,res:A.9.1,res:A.9.5,res:A.9.6,res:A.9.7,res:A.9.8,res:A.9.12,res:A.10.6}` in `PublishedHodgeBundleTheorems` / `\cref{res:P9.S8.R08}`).
     - Line 71 uses undefined `\varpi(a', n_{\mathrm{col}})` and `\Pi_{a'}`, and reuses C.1-reserved `a'` throughout lines 71--92.
     - Line 77 omits the `(with \log 0 := 0)` Lean totality convention when `N_{\mathrm{gen}} = 0` (`ShortGeneratorNormComparison.lean:87-88`).
     - Line 75 omits uniformity of `c_1` in `FlatExistsAt` (`c_1(\tau) = c_1` across components/places).
  2. **Minor proof gaps (lines 94--104)**:
     - Line 94 calls the central weight of `t_1` `"-4m_0"`, which in Borel notation `wtOf _ 0 (-4m_0)` has central exponent `-8m_0` (as in `R08.L1`(c)(ii)--(iii)).
     - Line 98 uses `\mathcal{B}_Y` forward before it is defined in `R22.L1`.
     - Line 102 computes `N_{\mathrm{gen}} \le 2[F_Y:\Q]r_L \le \dots` without separating `N_{\mathrm{gen}} = 0` (`\log 0 = 0`, trivial) from `N_{\mathrm{gen}} > 0` (`r_L > 0` so `\log N_{\mathrm{gen}}` is valid), as done in `ShortGeneratorNormComparison.lean:87-96`.
     - Line 104 writes `4\mathfrak{o} + C_b X_b^3 + \mathfrak{o} + \dots` cleanly, and can note `\mathfrak{o} \le 391 X_b^2 \le 391 X_b^5` (`5 \cdot 391 = 1955 \le 2000`).
  3. **Evidence bug**: `P9_S8_g.evidence.md:28` cites lines `26--75` for `CoveringDomainLatticeRegularity.lean`, whereas `covering_regular_at_domain` is at lines `69--75` (`weight_lattice_fg_on_domain` is `26--43`, `weight_lattice_span_on_domain` is `45--67`, `T.covering_domain_lattice_regularity` is `91--92`).
- **Exact fix**: Replace `a'` with `\alpha'`, define `\varpi(\alpha', n_{\mathrm{col}})` and `\Pi_{\alpha'}` explicitly in `(a)`, cite the full published Hodge-bundle inputs (`\cref{res:P9.S8.R08,res:P9.S8.R09}` / Appendix A inputs), add `(with \log 0 := 0)`, clarify central weight `-8m_0` / `\mathrm{wt}(0,-4m_0)`, avoid `\mathcal{B}_Y` by writing `"bad primes dividing 2d\abs{\operatorname{disc}(E)}M_Y"`, and split `N_{\mathrm{gen}}=0` vs `>0` in L102.

### 3. `P9.S8.R17.L3` (Short generators of character eigenlattices)
- **Verdict**: **MAJOR** (due to statement `DEVIATION`; proof verified)
- **Lean evidence**: PROOF-READ `MinimalGenusBound.lean:30-78`, STATEMENT-READ `EigenvectorMemSpanTwistedTraceImage.lean:11-27`.
- **Findings**:
  1. **Statement deviations (line 109)**: Adds `"V a finite-dimensional F_Y-vector space"` (`[FiniteDimensional K V]` is NOT assumed in `exists_short_eigen` at `MinimalGenusBound.lean:53`), and leaves `"conjugation-symmetric"` and `"admitting a Gram frame"` informal rather than stating `N_{\bar\sigma}(v) = N_\sigma(v)` (`hc`) together with the Gram-frame hypothesis (`HasGram N`) supplying the triangle inequality for finite sums (`norm_sum_le_of_gram`).
  2. **Minor proof detail (line 124)**: Clarify `N_\sigma(\gamma \cdot y) = N_\sigma(y)` by `S`-invariance when simplifying the trace bound.
- **Exact fix**: Remove `"finite-dimensional"`, write out `N_{\bar\sigma}(v) = N_\sigma(v)` explicitly alongside Gram-frame triangle inequality, and note `S`-invariance in L124.

### 4. `P9.S8.R17` (Short generators)
- **Verdict**: **BLOCKER / MAJOR** (Statement `WRONG` on quotient weight `u_1`, inverted `\eta_{\mathrm{Hodge}}`, and omitted closedness)
- **Lean evidence**: PROOF-READ `ErrorBudgetCondition.lean:19`, `BudgetAt.lean:22-27`, `ExistsShortSectionCoverHeight.lean:21-54`, `ShortOfInputs.lean:17-202`, `CoveringMinGenusBound.lean:27-50`, `MinimalGenusBound.lean:88-149`.
- **Findings**:
  1. **BLOCKER (inherited from L8)**: `\eta_{\mathrm{Hodge}}` inversion corrupts `\rho_B(u_1)` and `\zeta(u_1)`.
  2. **MAJOR — Wrong & incomplete quotient weight `u_1` (line 132)**: Describes `u_1` as `"obtained by floor-dividing the adjacent gaps of u_{wt} by T+d_{Fl}+1 with threshold shift c_0+2r at the signature jump p_j"`. In Lean (`Quo` -> `Wts.IsDiv` in `DividedWeightUnique.lean:48-52`), `u_1` is uniquely defined by anchor `(u_1)_{\tau,k-2}=0` and, for `0 \le \ell < r-1`:
     \[
       u_{1,\tau,\ell} - u_{1,\tau,\ell+1} = \floor[\Bigg]{\frac{u_{\mathrm{wt},\tau,\ell} - u_{\mathrm{wt},\tau,\ell+1} + \delta_{\ell+1,p_j}(-c_0 - 2r + 2) + (1 - \delta_{\ell+1,p_j})\cdot 2}{T + d_{\mathrm{Fl}} + 1}}.
     \]
     The TeX omits `(u_1)_{\tau,k-2}=0`, omits `+2` when `\ell+1 \neq p_j`, and prints the wrong sign/constant at `p_j`.
  3. **MAJOR — Omitted closedness & imprecision in hypotheses (line 130)**: Both `ShortAlt` (`covering_short_of_deep_size_flatDeg`) and `MinimalGenerator` (`covering_gmin_of_gram_deep_size`) are `Closed FamHyp` statements (`CoversCondition`, requiring `\exists \eps_1 > 0` such that `\forall \eps \in (0,\eps_1], \exists \mathbf{K}` for `\mathbf{K}`-large admissible families `\Fam \in \cls_{\Fam}` at `C_H`, holding at compatibility-tied points `RowsTAlt`), and take full `PublishedHodgeBundleTheorems` (`ToKnownTheoremsOf.lean:7-35`, not just `R09`). Also note `C` in `(a)` depends only on `C_{\mathrm{sh}}` from `R17.L2` (`cover_height_short_section_alt` constructs `C = 693 C_{\mathrm{sh}}` before quantifying over `\Fam`), while `ShortAlt` packages `\exists C \ge 0` inside `Closed FamHyp`.
  4. **Minor proof inaccuracies (lines 142--161)**:
     - Line 142 writes `e = \floor{3\Lx/\log 3}` (missing `(\cdot)_+` / note `3\Lx/\log 3 > 0`, `expL`).
     - Line 149 does not show why `d_{\mathrm{Fl}}^2 P_* \le T \le b` (`P_* \ge 1`, `m \le k` gives `d_{\mathrm{Fl}}^2 P_* \le P_*^2 d_{\mathrm{Fl}}^2 k/m \le T`, and `T \le T P_* \le \sqrt{b} \le b`) or why `h_0 \ge P_* T r f^2 m^2 k d_{\mathrm{Fl}}` (`WtNum`).
     - Line 159 reuses C.1-reserved `a'`, cites `R04` instead of `\cref{res:P3.S4.R04b}` (`n_V \ge 8fr+4`, `(B1)+(B3)`), and omits mentioning conjugation symmetry `N_{\bar\sigma}=N_\sigma` (`R17.L3`) for the Petersson norm (`keeps_cusp_lattice_norm` / `DeepGoodAt` Gram frame).
- **Exact fix**: Fix Conventions L8 `\eta_{\mathrm{Hodge}}`; replace L130--135 with the exact `Closed FamHyp` quantification, `PublishedHodgeBundleTheorems` inputs (`\cref{res:P9.S8.R08,res:P9.S8.R09}` / Appendix A), and exact floor-division + anchor formula for `u_1` (citing `hostN_alt`, `wtN_z`, `R04a,R04b,R05` for point size inputs); fix `a' -> \alpha'`, `e = \floor{3\Lx/\log 3}_+`, `R04 -> R04b`, and missing arithmetic/symmetry notes in proof.

### 5. `P9.S8.R17a.L1` (Existence and Vandermonde defect bound for the quotient weight)
- **Verdict**: **BLOCKER / Minor** (Statement `DEVIATION` via L8 `\eta_{\mathrm{Hodge}}` & C.1 clashes; `(0,1)` error in proof)
- **Lean evidence**: PROOF-READ `SizeBoundStatement.lean:38-107`; STATEMENT-READ `DividedWeightUnique.lean:14-52`, `DividedWeightGapsBlockAndBar.lean:18-44`, `StrictAntiOfStep.lean:18-56`, `WeightDivisionL1Bound.lean:50-73`, `WeightDegreeDefectLeOfDividedWeightStatement.lean:10-12`.
- **Findings**:
  1. **BLOCKER (inherited from L8)**: inverted `\eta_{\mathrm{Hodge}}` contradicts the explicit parenthetical `(so u'_{1,\tau,a}-u'_{1,\tau,l}=u_{1,\tau,a}-u_{1,\tau,l}-3r for a<p_j\le l)` on L185.
  2. **Minor statement issues (lines 174--197)**:
     - C.1 reserved-letter clashes: `a` (index, lines 178, 183, 185, 202--215) and `\tilde b` (bound, lines 174, 179, 196, 215).
     - Line 192 repeats redundant `"whenever 0<w_\tau for all \tau\in\Phi_H"` already assumed in `w\colon\Phi_H\to\R_{>0}` on L174.
     - Line 183 should note `\floor{\cdot}` is integer floor division (`Int.ediv`, matching Lean's `u₁` definition since `T_1 \ge 1`).
  3. **Minor proof error (lines 209, 213)**:
     - Line 213 claims `"each factor lies in (0,1)"`, which is false when `l < p_j` or `p_j \le a` (where `q_{\tau,a,l} = 1`, as proved in `SizeBoundStatement.lean:88-92`). Factors lie in `(0, 1]`, and `\rho_B(u_1) < 1` holds because `0 < \operatorname{vd}(u'_1)` and `0 < \operatorname{vd}(u_1)` (strict antitonicity, `rhoOf_lt_one`; moreover `1 \le k_c < p_j < r` provides a crossing pair with factor strictly in `(0,1)`).
- **Exact fix**: Fix Conventions L8; rename `a, l, \tilde b` to `\ell_1, \ell_2, B_0`; drop the redundant clause in (iii); clarify integer floor division; fix `(0,1)` -> `(0,1]` in L209/213 and justify `\rho_B(u_1) < 1` from `0 < \operatorname{vd}(u'_1), \operatorname{vd}(u_1)`.

### 6. `P9.S8.R17a` (Parameter estimates)
- **Verdict**: **BLOCKER / MAJOR** (Statement `WRONG` on `u_{\mathrm{wt}}^{\mathrm{run}}(s)` & L8 `\eta_{\mathrm{Hodge}}`; wrong `\cref`s in statement & proof)
- **Lean evidence**: PROOF-READ `HostN.lean:13-38`, `HostBoundHolds.lean:15-109`, `WtNZ.lean:17-28`, `WeightBoundHolds.lean:45-186`, `EntRCloudSub.lean:21-147`, `SizeAltBis.lean:18-24`, `SizeBoundStatement.lean:196-359`, `AnchorHolds.lean:20-25`, `AnchorBoundStatement.lean:43-210`, `SizesOfCover.lean:26-121`, `LogKappaLengthBounds.lean:63-116`, `ZedSize.lean:27-48`, `WtsLe.lean:36-48`, `WeightParamCoeffSumBound.lean:320-411`, `WtSize.lean:42-54`, `WeightParamCoeffSumLeAtIndex.lean:286-362`, `WeightsAtPoint.lean:27-39`; STATEMENT-READ `LiftWeightNumerator.lean:16-17`, `SizeAt`, `AnchorAt`, `SizesOfCoverStatement.lean:19-20`, `WeightsAtPointStatement.lean:19-20`, `SevenMulHeightBoundLeHalfOfParametersStatement.lean:5-7`.
- **Findings**:
  1. **BLOCKER (inherited from L8)**: inverted `\eta_{\mathrm{Hodge}}` falsifies `u'_1`, `\rho_B(u_1)`, `\zeta(u_1)`, and `u_M := u_{\mathrm{wt}} - c_0\eta_{\mathrm{Hodge}}` in (b), (c), (e).
  2. **MAJOR — False formula for `u_{\mathrm{wt}}^{\mathrm{run}}(s)` & undefined symbols (lines 243, 253, 259)**:
     - Line 243 writes `(where u_{wt}^{run}(s) denotes the s-th iterate of the quotient-weight recurrence)`, which is false: in Lean (`WtPar.wt s` in `BarCompSubsetClosure.lean:104-116`), `u_{\mathrm{wt}}^{\mathrm{run}}(s) := \kappa_{\mathrm{tan}} + u_2 + (d_{\mathrm{Fl}} + s)u_1`, where `u_2 := u_1 + r_{\mathrm{rem}}`.
     - Line 259 uses undefined `\mathrm{rem}(u_1)` (the remainder weight `r_{\mathrm{rem}}` of `(u_M - \kappa_{\mathrm{tan}}) \bmod T_1`).
     - Line 253 uses undefined `e \ge 4` (`e := \floor{3\Lx/\log 3}_+ \ge 4`).
  3. **MAJOR — Omitted closedness (`Closed FamHyp`) & wrong `\cref`s (lines 220, 268--274)**:
     - Line 220 omits `Closed FamHyp` quantification (`HostNAlt`, `LiftWeightNumerator`, `SizeCondition`, `AnchorCondition`, `size_bounds_for_family_alt`, etc. hold closedly on `\cls_{\Fam}` for `0 < \eps \le \eps_1` and `\mathbf{K}`-large admissible families, at compatibility-tied points) and cites `\cref{res:P3.S4.R04}` (`Val`, i.e., explicit values `(V1)--(V4)`) instead of the parameter/block-length records `\cref{res:P3.S4.R04a,res:P3.S4.R04b}` (plus `R03, R09a, R10`).
     - Line 268 cites `(Z18)` and `(P3.S4.R04, R05)`, whereas `n \ge x^{2+8\eps-\theta_s}` drops the subscript from `\theta_s = \eps/100` (`R05`), and `t \le x^{C_t}` used in `HostBoundHolds.lean:104` comes from `(S20)` (`\cref{res:P3.S4.R03}`), not `(Z5)` (`t \le x^{C_t+\theta_s}`).
     - Line 270 attributes `"the block-length conditions (T3)--(T32)"` to `\cref{res:P3.S4.R04}` (which has `(V1)--(V4)`, NOT `(T3)--(T32)`!); `(B1)--(B7)` are in `\cref{res:P3.S4.R04b}` (and `(T3)--(T32)` in `\cref{res:P0.S2.R04e}`). Also `S_c, \eta_{\mathrm{sz}}, T_O` are used without introduction, and `40(S_c+\eta_{\mathrm{sz}}) \le w_\flat(n)` comes from `P_* \ge 40` and `(Q12)`/`(Z14)` (`mul_widths_le`).
     - Line 272 claims `d_{\mathrm{Fl}}^2 P_* \le T` and `z_0 \ge 160` imply `d_{\mathrm{Fl}}^2/T \le 1/100`; in Lean (`SizeBoundStatement.lean:343-347`), `100 \le P_*^2` and `P_*^2 d_{\mathrm{Fl}}^2 \le T` directly yield `d_{\mathrm{Fl}}^2/T \le 1/100`.
     - Line 274 contains a bare census label `"(by P33)"` without `\cref` (violating W2/W6!) instead of `(\cref{res:P3.S4.R04a}, (Q7); equivalently \cref{res:P3.S4.R05}, (Z17))` together with `w_\flat(n) \le 8b` (from `w_\flat(n) \le 2a_\tau` and `\abs{a_\tau} \le 4b`). Also note `e_{\tau,j}` comes from `\Phi_H \simeq \Pl` (`sum_e_le`).
     - Line 280 should note `\log\rd_E \le 2\Lx` comes from dividing `\log\abs{\operatorname{disc}(E)} \le 4f\Lx` by `[E:\Q] = 2f`, and clarify `M = 10` (`WtSz.at_pt`) gives `P_*^{10} \le b`.
- **Exact fix**: Fix Conventions L8; define `\kappa_{\mathrm{tan}}, r_{\mathrm{rem}}, u_2, u_{\mathrm{wt}}^{\mathrm{run}}(s)` accurately; add closedness quantification matching `Closed FamHyp`; define `e := \floor{3\Lx/\log 3}_+`; fix all wrong/bare `\cref`s (`R03, R04a, R04b, R05, R09a, R10`) and `\theta_s` / `100 \le P_*^2` / `w_\flat(n) \le 8b` details in the proof.

### 7. `P9.S8.R22.L1` (Degree shift under twisting by flat sections and root sections)
- **Verdict**: **MAJOR** (Statement `DEVIATION`: missing `\cref{res:A.9.7}`, wrong definition of `\mathcal{B}_Y`, spurious evenness assumption + C.1 clash)
- **Lean evidence**: PROOF-READ `FlatVal.lean:13-31`, `FlatLineC1LogBound.lean:30-58`, `DvdOfMemBadPrimes.lean:27-94`, `FlatLineThetaRootTwistTwistingSection.lean:38-91`, `ExistsTwSecOfConst.lean:54-123`, `TwistedWeightDegree.lean:16-45`, `CuspFormSupLatticeDegreeTwistLowerBound.lean:20-65`, `AbsLogRootDiscSubLogHostPrimeLe.lean:47-64`, `ExistsFlatSecRankZero.lean:681-769`; STATEMENT-READ `FlatValStatement.lean:11-12`, `T.abs_logRootDisc_sub_log_hostPrime_le`, `TwistingSectionPreservesHermitianLatticesRanksStatement.lean:8-10`, `KeyRootTw.exists_twSec_keyRoot`, `T.component_ranks_degrees_add_with_masses`.
- **Findings**:
  1. **MAJOR — Missing classical hypothesis (line 285)**: `flat_root_twist` (`FlatLineThetaRootTwistTwistingSection.lean:38`) explicitly requires `GlobalTheory.Published.AbelianDeRham` (`\cref{res:A.9.7}`), and deriving `UnramPts` from `Y` uses `unramified_points_of_deep_cover` (`PublishedHodgeBundleTheorems`, `\cref{res:P9.S8.R08}` / `\cref{res:A.9.7}`).
  2. **MAJOR — Wrong definition of `\mathcal{B}_Y` (line 285)**: States `\mathcal{B}_Y` is `(primes dividing Q_S q d g_0 g_1\cdot 15)`. In Lean (`FlatTw.badPrimes` at `MulSmulIdemMem.lean:268-270`), `\mathcal{B}_Y` is the set of primes dividing `2 d \abs{\operatorname{disc}(E)} M_Y` (since `l_2.A = 1` on a good deep cover). `BadLog.dvd_of_mem_badPrimes` proves every `p \in \mathcal{B}_Y` divides `Q_S q d g_0 g_1 \cdot 15`.
  3. **MAJOR — Spurious evenness assumption + C.1 reserved-letter clashes (lines 288--296)**: Part (b) writes `"weight (u_{\mathrm{wt}}, n_{\mathrm{wt}}) ... with n_{\mathrm{wt}} even"`. Here `u_{\mathrm{wt}}` collides with the anchored weight `u_{\mathrm{wt}}` of Conventions, `n_{\mathrm{wt}}` reuses C.1-reserved `n`, AND evenness of `n_{\mathrm{wt}}` is spurious: `flat_root_twist` line 87 holds for ANY `(u : Weight Dw) (n : \Z)`, because `wtOf Dw u n` automatically has even central weight `2n` (`TwistedWeightDegree.degW_twist` line 283 requires `Even G.2`, which is `even_wtOf u n : Even (wtOf Dw u n).2`!). Replace with `(\lambda, \mathsf{n}) \in (\Z^r)^{\Phi_H} \times \Z` and specify `GoodW` (global goodness on `Y`).
  4. **Minor proof gaps (lines 305--323)**:
     - Line 305 omits `unramified_points_of_deep_cover` and uniqueness of `c_1` across components (`FlatExistsAt.c1_eq`).
     - Line 309 cites `log_level_le` without explaining `dvd_of_mem_badPrimes` (every prime dividing `\operatorname{disc}(E)` divides `Q_S q d` by `\cref{res:P2.S1.R09}`~(c1), plus `2\mid Q_S` and `M_Y = g_0 g_1 15^e`) and why `\log(Q_S q d g_0 g_1 \cdot 15) \le 40\Lx`.
     - Line 317 introduces `\deg_{\mathrm{lo}}(t_1)` without briefly defining the twisting lower degree, and line 319 drops `-\log d` in `\log\rd_E - \log d` without citing `\abs{\log\rd_E - \log d} \le \log\rd_E` (`\rd_E \ge \sqrt{d} \ge 1`, `\cref{res:P2.S1.R09}`, formalized as `GlobalTheory.T.abs_logRootDisc_sub_log_hostPrime_le`).
- **Exact fix**: Add `PublishedHodgeBundleTheorems` / `\cref{res:A.9.7}` to hypotheses; define `\mathcal{B}_Y := \{p \text{ prime} : p \mid 2d\abs{\operatorname{disc}(E)}M_Y\}`; replace `(u_{\mathrm{wt}}, n_{\mathrm{wt}})` `"with n_{\mathrm{wt}} even"` by arbitrary `(\lambda, \mathsf{n}) \in (\Z^r)^{\Phi_H} \times \Z` (noting `S_{(\lambda,\mathsf{n})}(Y) := S_{\mathrm{wt}(\lambda,\mathsf{n})}(Y)` has central weight `2\mathsf{n}`); clarify global goodness; fill in `dvd_of_mem_badPrimes`, `\deg_{\mathrm{lo}}`, and `abs_logRootDisc_sub_log_hostPrime_le` in the proof and `.evidence.md`.

### 8. `P9.S8.R22` (The flat twist)
- **Verdict**: **BLOCKER / MAJOR** (Statement `WRONG` via L8 `\eta_{\mathrm{Hodge}}` & missing inputs/closedness; **circular/false justification in proof** on L343)
- **Lean evidence**: PROOF-READ `FlatAtOfSplitCovering.lean:28-90`, `FlatBoundOfAnchor.lean:34-43` (and `76-103`), `ExistsCoreGoodMatch.lean:102-113`; STATEMENT-READ `FlatAt`, `WtNum`, `FlatSplit.exZ_shift_neg`, `FlatSplit.congr_exZ`.
- **Findings**:
  1. **BLOCKER (inherited from L8)**: inverted `\eta_{\mathrm{Hodge}}` falsifies `S_{\kappa_j - c_0\eta_{\mathrm{Hodge}}}(Y)` and `u_M` throughout statement and proof.
  2. **MAJOR — Circular/false proof step (lines 343--346)**: Line 343 claims: `"apply R22.L1(b) to the weight (u_M, 0) (which is good on Y and of positive cusp-space rank by R08)"`. That is **FALSE**: `\cref{res:P9.S8.R08}` (`DeepGoodAt`, `P9_S8_e.tex:120-121`) gives goodness at `\mathrm{wt}(u_M, 0)` and **positivity of rank at `\mathrm{wt}(\kappa_j - c_0\eta_{\mathrm{Hodge}})`**, NOT at `(u_M, 0)`! In Lean (`FlatAtOfSplitCovering.lean:42-58,87`):
     1. First apply `R22.L1(b)` to `(u_M, 0)` using **only** goodness (`hDG.2.2.2.1`), obtaining `\rk S_{(u_M+\widetilde{a},\,\floor{n_V/2})}(Y) = \rk S_{(u_M,0)}(Y)` and the unnormalised Arakelov degree inequality `2\widehat{\deg}(...) \ge 2\widehat{\deg}(u_M,0) + \rk(u_M,0)(\dots)`.
     2. Next, `exZ_shift_neg` (using evenness of `n_V`) and `congr_exZ` identify the weight character of `(u_M+\widetilde{a},\floor{n_V/2})` with `\kappa_j - c_0\eta_{\mathrm{Hodge}}`, yielding equality of ranks `\rk S_{\kappa_j-c_0\eta_{\mathrm{Hodge}}}(Y) = \rk S_{(u_M,0)}(Y)` and slopes `\mu`.
     3. Only **now** does `\rk S_{\kappa_j-c_0\eta_{\mathrm{Hodge}}}(Y) > 0` from `R08` (`hDG.2.2.2.2.1`) force `\rk S_{(u_M,0)}(Y) > 0`, allowing division of the degree inequality by `\rk S_{u_M}(Y) > 0` (`le_of_mul_le_mul_left hdeg hR`, line 87)!
  3. **Statement deviations (lines 328--338)**:
     - Omits `PublishedHodgeBundleTheorems` (`\cref{res:A.9.7}`, plus `\cref{res:P9.S8.R09}`/`\cref{res:P9.S8.R08}` for `unramified_points_of_deep_cover`).
     - Part (b) (`FlatnessCondition` via `flat_alt_alt`) is a `Closed FamHyp` property (`\exists \eps_1 > 0, \forall \eps \in (0,\eps_1], \exists \mathbf{K}` for `\mathbf{K}`-large admissible families `\Fam \in \cls_{\Fam}`), not a statement for arbitrary `\eps \in (0, 1/52)` without `\mathbf{K}`-largeness.
     - Clarify that `S_{\kappa_j - c_0\eta_{\mathrm{Hodge}}}(Y)` carries central weight `\floor{n_V/2}` (`\mathrm{wt}(\lambda_0(\kappa_j) - c_0\eta_{\mathrm{Hodge}}, \floor{n_V/2})`, matching `n_V` in Borel notation of `\cref{res:P9.S8.R08}`).
- **Exact fix**: Fix Conventions L8; add published Hodge-bundle / `AbelianDeRham` inputs and `Closed FamHyp` quantification to `R22`; clarify central weight of `S_{\kappa_j-c_0\eta_{\mathrm{Hodge}}}(Y)`; reorder lines 343--353 to follow the exact non-circular Lean proof of `FlatAtOfSplitCovering.lean`.

---

## Completeness & Rules W1--W12 Audit

- **Completeness**: All 3 units from `results_part9.jsonl` (`P9.S8.R17`, `P9.S8.R17a`, `P9.S8.R22`) and their 5 split helper lemmas are present in valid topological file order, labelled `res:<id>`, with `\Origin{F}` and `\Lean{...}` lines. Every internal `\cref` is strictly backward. No Ledger remarks are present or needed (all proofs are reconstructed down to routine `\LeanRef` verifications).
- **W2 & W6 violations**: Conventions L8 (`a`), `R17.L1` L56, 60 (`q, b, r'`), `R17.L2` L71--96 (`a'`), `R17` L159 (`a'`), `R17a.L1` L174--215 (`a, \tilde b`), `R22.L1` L288--296 (`u_{\mathrm{wt}}, n_{\mathrm{wt}}`) violate C.1 reserved-letter rules. Bare label `"(by P33)"` (L274) and undefined symbols `\Pi_{a'}, \varpi, \mathrm{rem}(u_1), e` (L71, L253, L259) violate W2/W6.
- **W7 violation**: Two `\LeanRef` targets on L42 (`GlobalTheory.ShortIntegers.*`) fail verification via `rhq.py sig`. All remaining 54 `\Lean` and 81 `\LeanRef` targets exist and were verified genuinely routine or accurately referenced.
- **W10 check**: No em dashes; British spelling used; `amsart` environments respected.

---

## Pre-Repair Tallies

- `blockers_found`: **1** (inverted sign of `\eta_{\mathrm{Hodge}}` in Conventions L8, inverting `u'` and `u_M` across `R17`, `R17a.L1`, `R17a`, `R22`)
- `majors_found`: **5** (broken `\LeanRef`s in `R17.L1`; wrong `u_1` definition & missing closedness/`PublishedHodgeBundleTheorems` in `R17`; wrong `u_{\mathrm{wt}}^{\mathrm{run}}(s)` / undefined `\mathrm{rem}(u_1), e` / wrong `\cref`s & bare `P33` / missing closedness in `R17a`; missing `\cref{res:A.9.7}` / wrong `\mathcal{B}_Y` / spurious evenness + C.1 clash in `R22.L1`; circular/false `\rk S_{u_M}(Y)>0` appeal in `R22` proof + missing inputs/closedness in `R22` statement)
- `wrong_statements_fixed`: **7** (out of 8 numbered results: **3 `WRONG`** [`P9.S8.R17`, `P9.S8.R17a`, `P9.S8.R22`] and **4 `DEVIATION`** [`P9.S8.R17.L2`, `P9.S8.R17.L3`, `P9.S8.R17a.L1`, `P9.S8.R22.L1`]; only `P9.S8.R17.L1` is `EXACT`)
- `pages_before_repair`: **15**
