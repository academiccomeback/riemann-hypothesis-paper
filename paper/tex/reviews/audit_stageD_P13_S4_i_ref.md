# Stage D Independent Blind Referee Report — `P13_S4_i`

- **Section file:** `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_i.tex`
- **Target audited:** `res:P13.S4.R10a.L12` (changed by Stage D; lemma, line 235) and accompanying setting clauses `(B8)`--`(B9)` (lines 22--26).
- **Blind unfolding notes (written strictly before reading `.tex` or `audit_stageD_P13_S4_i.md`):** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P13_S4_i/blind_lean_notes.md`.
- **Compile verification:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S4_i.tex" --name P13_S4_i_stDref` — `OK`, 53 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines, `0` raw non-ASCII bytes, `0` overfull boxes in edited lines.

---

## 1. Verdict Summary

| # | Result | First Lean root | Verdict (before referee repair) | Statements corrected |
|---|---|---|---|---|
| 1 | `res:P13.S4.R10a.L12` | `GlobalTheory.T.coreConstants_eq_vacuumIdentity_up_to_phase` | **DEVIATION** | `1` (repaired to `EXACT` in place) |

Totals: `results_audited = 1`, `exact = 0`, `deviations = 1`, `wrong = 0`, `not_checked = 0`, `statements_corrected = 1`, `compiled = true`.

---

## 2. Independent Audit Findings on Stage D Repair

The Stage D pass substantially improved `res:P13.S4.R10a.L12` (correctly disambiguating $\chi^{(2)}_{W,j}=\mu_{0,j}\eta^{-1}$ from $\chi_{W,j}=\mu_{0,j}$, restoring `IsDict`/`FrameTie`/`relab=id`/`GoodEmb` without pinning in `(a)`, generalizing `(b)` to arbitrary $(k,\sigma,\mathrm{bad})$, and restoring $e_2$ and general $(\mathrm{bad}, N)$ in `(c)`). However, our independent field-by-field Lean unfolding identified four remaining statement-level precision defects (plus two minor proof-level tightenings), justifying a pre-repair verdict of **`DEVIATION`**:

1. **Omitted finite-residue-field condition (`T.FinRes`) in `BddAll` gloss of `L12`(c):**
   - *Lean:* `GlobalTheory.GoodPts.BddAll` quantifies over `(T : CDVR) (io : c.F →+* T.Fr) (e : ℕ), OverLa la T.V io e → ∀ y : IntFr Xo c T io, y.IsAlg → InV T (io κ * evI y f)`, where `CDVR` enforces `CharZero T.V` and `IntFr.IsAlg` is literally defined as `T.FinRes` (finite residue field).
   - *Stage D text:* Line 246 wrote "for every complete discrete valuation ring $T=(T_V,T_{\mathrm{Fr}})$ with $\iota_0\colon c_C\to T_{\mathrm{Fr}}$ extending $\lambda$ with positive ramification index and every algebraic integral framed point $z$ over $(T,\iota_0)$", leaving "algebraic" undefined and dropping the finite-residue-field guard `T.FinRes` (in contrast with `res:P13.S4.R10a.L17` line 210, which defines the exact same term using `characteristic 0 with finite residue field`).
   - *Repair:* Restated the `BddAll` gloss in `L12`(c) to specify characteristic $0$ and finite residue field explicitly, cross-referencing `res:P13.S4.R10a.L17`.

2. **Sign ambiguity on $\kappa_0 = -2\xi_0$ in `L12`(a)(i) (`IsMod` vs `ModelW`):**
   - *Lean:* For each component datum $X = U_C.X(k)$, `Formalism.L2.Pj.ModelW` sets `X.ξ0 = -D.host.xi0` and `GlobalTheory.AdTh.IsMod` sets `X.κ0 = -(2 * D.host.xi0) = 2 * X.ξ0`.
   - *Stage D text:* Line 244 wrote "every component datum of $U_C$ is a model of $\Wj j$ with CM type $\{\tau_D(\rho)\}$ and $\kappa_0=-2\xi_0$" without identifying $\xi_0$ as the host parameter `D.host.xi0` (never introduced earlier in `P13_S4_i.tex`), risking a sign inversion if $\xi_0$ is read as `X.ξ0`.
   - *Repair:* Clarified "component parameter $-\xi_0$ and $\kappa_0=-2\xi_0$, where $\xi_0$ is the host parameter of $D$".

3. **Blanket `FramePin` hypothesis `(B9)` over clauses that do not need it + forward reference to `L3`:**
   - *Lean:* Only `coreConstants_eq_vacuumIdentity_up_to_phase` (`baseCc_of_framePin`) requires `FramePin`; `vacuumIdentityConstants_cover_of_dominantPins` (`covCc_of_pinned`), `uniformisedCover_isDictionary_frameCompatible` (`cover_dict_frameTie`), and `exists_forms_theta_short_series_identity` (`exists_forms_of_transSum`) do not require `FramePin` (only $V_T(j)=\Wj j$ at $\sigma_0$ and, for `covCc`/`exists_forms`, a unit phase $\mathrm{ph}'$ verifying `BaseCc`); and `splitSupportedClassScalar_mem_valuationRing` (`clsScal_mem_valRing`) requires neither clause of `(B9)`. Furthermore, `L12` opened with "In the setting of \cref{res:P13.S4.R10a.L3}" even though `L3` appears *after* `L12` and fixes $u, c_0$ which are unused in `L12`.
   - *Repair:* Scoped the lemma header to "Fix a lift $j$ in the setting of \cref{res:P13.S4.R10a}, and assume `(B1)--(B8)` together with $V_T(j)=\Wj j$ at $\sigma_0$ (the first clause of `(B9)`)", placed the frame pin of `(B9)` specifically on the first sentence of `(a)`, noted its absence in the remaining assertions of `(a)` and in `(b)`, and stated `(c)` for any unit-modulus $\mathrm{ph}'$ verifying the base vacuum identity.

4. **Missing domain guard `hx'` in `CcIs`, unglossed symbols, `(B9)` notation collision, and minor proof polish:**
   - Added `(with $x$ in the domain of component $k$)` to the prose definition of `CcIs` (matching `hx' : (dict h).2 ∈ (U.X (dict h).1).dom`).
   - Glossed $\mathrm{wtA}(\kappa_j)$ and $\mathrm{mult}(\tau)$ in the definition of $\deg\kappa_j$ (`degA`), and glossed `HHa` (annihilated by the identity-pairing Laplacians, row-invariant, row multidegree $\mathrm{wtA}(\kappa_j)$) for $Q'$ in `(c)`.
   - Resolved the same-sentence collision of $\theta$ in `(B9)` (archimedean data $\theta(\rho)$ vs. Riemann theta function of $Y$) by writing $\vartheta_Y$ for the Riemann theta function of $Y$ in `(B9)` and in the proof of `L12`(a).
   - Tightened two proof details: in `L12`(a), multiplying the vacuum identity by $\exp(\frac{\pi}{2}\sum_a H_x(\mathrm{pv}(v),\mathrm{pv}(v)))$ before cancelling $\mu_j(h)\vartheta_Y(\mathrm{pv}(v))^{n_V(j)}$ (matching `CoreConstantsEqVacuumIdentityUpToPhase.lean:249-255`); in `L12`(b), specifying that the valuation subring $A\subseteq\C$ lies *over $\lambda$* (so $\{x\in\cO_k:v_A(\sigma(x))<1\}=\lambda$, needed by `val_le_one_of_mem`).

---

## 3. Verification of All 9 `\Lean` Roots and All Proof Citations

- **All 9 `\Lean` roots of `res:P13.S4.R10a.L12` verified** (5 distinct theorems: 4 `(Statement, Proof)` pairs + `uniformisedCover_isDictionary_frameCompatible` backed by `cover_dict_frameTie`):
  - `GlobalTheory.T.coreConstants_eq_vacuumIdentity_up_to_phase` / `GlobalTheory.LevelSeries.PinBase.baseCc_of_framePin` -> `L12`(a), sentence 1.
  - `GlobalTheory.T.vacuumIdentityConstants_cover_of_dominantPins` / `GlobalTheory.LevelSeries.covCc_of_pinned` -> `L12`(a), sentence 2.
  - `GlobalTheory.T.uniformisedCover_isDictionary_frameCompatible` (`GlobalTheory.LevelSeries.cover_dict_frameTie`) -> `L12`(a), sentence 3.
  - `GlobalTheory.T.splitSupportedClassScalar_mem_valuationRing` / `GlobalTheory.LevelSeries.clsScal_mem_valRing` -> `L12`(b) (via `isPair_record_ofFive` and `referenceTuple_secondSplittingCharacter`).
  - `GlobalTheory.T.exists_forms_theta_short_series_identity` / `GlobalTheory.LevelSeries.SerId.exists_forms_of_transSum` -> `L12`(c) (with `l_C.GoodAt \ell` verified unconditionally for every prime $\ell$ because $M_C = g_0 g_1 p_C$ with $g_0 \ne g_1$ odd primes $\ge 3$, $\gcd(p_C, g_0 g_1) = 1$, $p_C \ge 1$; `Λ.Unimod` and `Λ.TrivAt M_C` verified via `exists_conjLat_unimod_bd`; `Dom` and `LastPos` verified via `models_at_record_ofFive`).
- **35/35 unique Lean names** in `res:P13.S4.R10a.L12` (statement + `\Lean` + proof) verified present in the archive via `rhq.py`.
- **All `\cref` targets** in `L12` verified present in `label_index.tsv`; consumer call sites in `res:P13.S4.R10a.L3` (lines 287, 300) verified compatible with the repaired statement.
- **Final build:** `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P13_S4_i.tex" --name P13_S4_i_stDref` -> `OK`, 53 pages, `0` undefined control sequences, `0` multiply defined labels, `0` missing characters, `0` raw non-ASCII bytes.
