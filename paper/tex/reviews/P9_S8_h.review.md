# Referee Report for Chunk `P9_S8_h` (`P9.S8.R24`)

Reviewed files:
- TeX: [P9_S8_h.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S8_h.tex)
- Evidence: [P9_S8_h.evidence.md](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S8_h.evidence.md)
- Blueprint unit covered: `P9.S8.R24` ("Twisted multiplication maps") in [results_part9.jsonl](file:///E:/Riemann%20Hypothesis/paper/blueprint/results_part9.jsonl), expanded into seven numbered results (`res:P9.S8.R24.L1` through `res:P9.S8.R24.L6`, and `res:P9.S8.R24`).
- Pre-repair build check (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_h.tex" --name P9_S8_h_ref`): `OK P9_S8_h_ref pages=11`, undefined control sequences `0`, multiply defined labels `0`, undefined cross-chunk references `24`, overfull boxes `> 10pt`: `15` (max `49pt`).

## STATEMENT AUDIT

| ID | First Lean Root | Verdict | What Differed |
|---|---|---|---|
| `P9.S8.R24.L1` | `GlobalTheory.T.sections_separate_quotient_generic_fibre_descends` | DEVIATION | Omits the three classical hypotheses explicitly required in the Lean signature: `Principalisation` (\cref{res:A.9.1}), `NefNumerics` (\cref{res:A.9.2,res:A.9.6}), and `NadelVanishingAndNonKltDivisor` (\cref{res:A.9.3}). |
| `P9.S8.R24.L2` | `GlobalTheory.T.orbits_separated_by_regular_cusp` | DEVIATION | Injects spurious "at scale $x$" (no scale parameter $x$ exists in Lean); omits the $(e,o)$-goodness parameters of $Y$; uses $f$ in $c_0$ without stating $f = [E:\Q]/2$; omits \cref{res:A.9.2,res:A.9.6,res:A.9.10} (and \cref{res:P9.S8.R09}) from the classical inputs (`PublishedHodgeBundleTheorems`, `HSCore.Quoted`); allows $j \in \{1,\dots,m\}$ with $p_j, q_j \ge 1$ (which gives $j < m$). |
| `P9.S8.R24.L3` | `GlobalTheory.T.exists_short_integral_vector_of_determinant_bound` | DEVIATION | Wrong quantifier order: $\exists C \ge 0$ is quantified in Lean *before* $D, T, j, Y, e, o, L_\flat, c_1, \tau_{\mathrm{fr}}$, whereas TeX places it inside the scope of $D, Y, o, L_\flat, c_1$. Also injects non-existent "at scale $x$ and $L_x = x^\eps$", omits $1 \le j \le m$, $[E:\Q] = 2f$, $(e,o)$-goodness, and classical inputs (and uses `C.1` reserved $o$). |
| `P9.S8.R24.L4` | `GlobalTheory.LevelIsometry.keeps_cusp_lattice_norm` | DEVIATION | Omits $1 \le j \le m$ (so $p_j, q_j \ge 1$ gives $1 \le j < m$), $(e,o)$-goodness parameters of $Y$, and the core chain laws (`LawsJ T`); writes "weight $G$ of even degree" rather than clarifying even central weight (`Even G.2`). |
| `P9.S8.R24.L5` | `GlobalTheory.T.exists_psi_isTypeLevel_latDeep_eq_latN` | WRONG | First Lean root is a closedness theorem (`CoversCondition`) on `FamHyp` assuming `PublishedHodgeBundleTheorems`, `GramCondition`, and `DeepGoodness` (deriving host bounds via `hostN_alt 0`), whereas TeX states only a pointwise lemma combining `latDeep_eq_latN` and `log_card_le` (and omits $\mathfrak{o} = 391(fr L_x)^2$ in its description of $Y$). |
| `P9.S8.R24.L6` | `GlobalTheory.CovTop.DescentMaps.mapsCore` | EXACT | Matches `mapsCore` mathematically; minor clarifications desirable (`A_Y` coprime to `M_Y`, even central weight, $\rk_{\cO_{F_Y}}(L_\chi) = \dim_{F_Y}\operatorname{span}_{F_Y}(L_\chi)$, and avoiding `C.1` clashes $n, k, b, f, u$). |
| `P9.S8.R24` | `GlobalTheory.CovTop.DescentMaps.covering_descent_maps_compatible_alt` | WRONG | (1) Hypothesis (c) contains an **unbound variable $C$** in `$(x^{A_0})^{2C+200} \le b$` and turns an internally proved fact (`hostN_alt (2*C + 200)`) into an assumption while conflating `SizeCondition` (`SizeAt`) with its derived inequalities. (2) Conclusion falsely asserts `$\eps_1 = 1$ and zero threshold`, whereas `MapsCondition` (`Closed FamHyp ...`) has $\eps_1 = \min(\dots)$ from `Closed.and` and requires a largeness threshold $K$ (`Fm.Large K CH`); only the inner dummy `C` witness of `LiftsCondition` is $0$. (3) Conclusion drops $x > \xF$, $\iota \in I(x)$, $\CH$, and `RowsTAlt` (realised point compatibility and core-field/series ties). (4) Classical bundle list omits \cref{res:A.9.2,res:A.9.5,res:A.9.6,res:A.9.10} (and \cref{res:P9.S8.R09}); (a), (b), (d) miss pieces of `GramAt`, `DeepGoodAt` (positive rank at $\kappa_j - c_0\eta$ and component goodness at $u_M$), and `FlatDegAt` (flat-line existence at $-\operatorname{flatDegVal}(\log\Om)$, whereas $|c_1| \le 9r L_x$ comes from `(c)`). (5) `C.1` letter clashes $o$ and $n$. |

---

## Global / Structural Checks (`W1`--`W12`, `C.1`--`C.4`)

1. **Unit ordering & completeness (`W1`, `W8`)**: Chunk covers the single blueprint unit `P9.S8.R24`, factored cleanly into six supporting lemmas `P9.S8.R24.L1`--`L6` plus `P9.S8.R24`. All `\Lean{...}` and `\LeanRef{...}` declarations were checked via `rhq.py sig` and exist in the archive (note one `\LeanRef` pointer in `L3` is attached to the wrong theorem; see `L3` below).
2. **`C.1` reserved letters (`W6`)**: `C.1` reserves $x, \eps, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j$. In the Shimura-side statements and proofs (`L2`, `L3`, `L4`, `L5`, `L6`, `R24`), TeX reuses several reserved symbols:
   - `o` for field-size bound in `L3`, `R24` (should be $\mathfrak{o}$ as in `P9_S8_g.tex`);
   - `n` for $|S|$ in `L6`, `R24`, and dummy integer in `L3` (should be $N_{\mathrm{map}}$ as in `P9_S9_c.tex`);
   - `d` and `t` in `L2` Step 3 (`d = \dim V_Z`, `t = c_0 - m_0`);
   - `t` in `L3` Step 3; `x` in `L4` proof; `k` and `b` in `L6`; `f, u` for cusp forms in `L3, L6, R24` ($\mathsf{f}, \mathsf{u}$ in `P9_S8_e.tex`).

---

## Per-Unit Audits

### 1. `P9.S8.R24.L1` (`GlobalTheory.T.sections_separate_quotient_generic_fibre_descends`)
- **Verdict**: **MAJOR**
- **Lean Evidence**:
  - `SectionsSeparateQuotientGenericFibreDescendsStatement.lean:15-16` (`sections_separate_quotient_generic_fibre_descends`, PROOF-READ)
  - `SectionsSeparateQuotientGenericFibreDescends.lean:104-464` (`sections_separate_quotient_fibre`, `ampleAt_of_isBig_pull`, `exists_etale_restrict`, `sum_val_pull_eq_zero`, PROOF-READ)
  - `ExistsResolvedModification.lean:58-184` (`exists_resolved_modification`, PROOF-READ)
  - `SectionsAdjointNefSeparateEtaleFibre.lean:37-151` (`sections_separate_fibre`, PROOF-READ)
  - `ExistsIsolatedNonKltDivisorSmoothProjective.lean:36-56` (`isolatedNonKlt_smooth`, PROOF-READ)
  - `NadelVanishingCanonicalAddBoundary.lean:44-70` (`nadel_canonical_add`, PROOF-READ)
- **Findings**:
  1. **Statement deviation (`W2`)**: Omits the three published algebraic-geometry inputs (`NadelVanishingAndNonKltDivisor`, `NefNumerics`, `Principalisation`, i.e., \cref{res:A.9.1,res:A.9.2,res:A.9.3,res:A.9.6}).
  2. **Math error in Proof Step 4 (lines 30--41)**: TeX inverts every factor $m'/2$ vs $1/m'$ / $2/m'$:
     - TeX writes that $D_0$ is numerically proportional to $\frac{2}{m'} N_0$, the pair $(W'_\C, \frac{m'}{2} D_0)$ is not klt at $x_0$ and klt on $U'\setminus\{x_0\}$, $\sigma_M^* B_\C \equiv_{\mathrm{num}} \frac{1}{2} M_0 + \frac{m'}{2} D_1$, and $\mathcal{J} := \mathcal{J}(M_\C, \frac{m'}{2} D_1)$.
     - In Lean (`isolatedNonKlt_smooth` with $r=2$, `SectionsAdjointNefSeparateEtaleFibre.lean:57-110`, and `nadel_canonical_add`), $D_0$ satisfies $(D_0 \cdot C)/m' = (N_0 \cdot C)/2$, so $D_0 \equiv_{\mathrm{num}} \frac{m'}{2} N_0$ (equivalently $\frac{1}{m'} D_0 \equiv_{\mathrm{num}} \frac{1}{2} N_0$); the $\Q$-divisors in both the isolated non-klt construction and Nadel vanishing are $\frac{1}{m'} D_0$ and $\frac{1}{m'} D_1$ (NOT $\frac{m'}{2} D_0$ / $\frac{m'}{2} D_1$), and the numerical relation on $M_\C$ is
       \[
         \sigma_M^* B_\C \equiv_{\mathrm{num}} \frac{1}{2} M_0 + \frac{1}{m'} D_1, \qquad m = \frac{1}{2}(2m - 2c_0 - 1) + \frac{1}{m'} \cdot \frac{m'}{2}(2c_0 + 1).
       \]
  3. **Minor points in Proof Steps 1, 2, 4**:
     - Step 1 (line 21): `exists_resolved_modification` builds $f : M \to W'$ by factoring through $X' \times_W W'$ so $s \circ f = q \circ \varpi$ where $\varpi : M \to X'$ satisfies $\varphi \circ \varpi = \sigma_M$ (phrase explicitly).
     - Step 2 (line 24): `exists_etale_restrict` concludes only `Etale (f |_ U_0)` (étale), not finite étaleness of $f|_{f^{-1}(U_0)}$.
     - Step 4 (line 42): $U_0 \subset W'$ is base-changed to $U_{0,\C} \subset W'_\C$ before intersecting with $U' \subset W'_\C$ to form $U_M = f_\C^{-1}(U_{0,\C} \cap U')$.
- **Exact Fix**: Add classical inputs \cref{res:A.9.1,res:A.9.2,res:A.9.3,res:A.9.6} to the statement; correct $\frac{2}{m'} N_0 \mapsto \frac{m'}{2} N_0$ and $\frac{m'}{2} D_i \mapsto \frac{1}{m'} D_i$ throughout Step 4; change "finite étale" to "étale" in Step 2; clarify $\varpi$ in Step 1 and base change $U_{0,\C}$ in Step 4.

---

### 2. `P9.S8.R24.L2` (`GlobalTheory.T.orbits_separated_by_regular_cusp`)
- **Verdict**: **MAJOR**
- **Lean Evidence**:
  - `ExistsCuspRegularLevelDeterminant.lean:27-207` (`separate_orbits_by_cusp`, `exists_cusp_regular_level_determinant`, `orbits_separated_by_regular_cusp`, PROOF-READ)
  - `ExistsNeatPrimeLevelAutSubgroupUnipotent.lean:75-115` (`exists_neatPrime_unipAt`, PROOF-READ)
  - `LevelAutomorphismUnipotentFixesComplexPointEqOne.lean:31-230` (PROOF-READ)
  - `HodgeLineBundleRationalLinearEquivClass.lean:21-63` (PROOF-READ)
  - `ExistsDescentLinearisedLineBundleFiniteGroupQuotientStatement.lean:15-16` (STATEMENT-READ), `ExistsDescentLinearisedLineBundleFiniteGroupQuotient.lean:59-132` (PROOF-READ)
  - `HodgeLineBundleBignessOnShimuraVariety.lean:21-97` (`hodgeLineBundle_isBig`, PROOF-READ)
  - `ExistsToroidalCanonicalBundleWeightLine.lean:21-58` (`exists_kap_theta`, PROOF-READ)
  - `ExistsLogKodairaSpencerDivisorToroidalComponent.lean:25-69` (`exists_logKS_div`, PROOF-READ)
  - `ExistsCartierDivisorDetLieEigenpartsToroidal.lean:60-99` (`exists_detDiv`, PROOF-READ)
  - `ExistsVectorGroupDeterminantsNeZero.lean:10-134` (`exists_vec_det_ne_zero`, PROOF-READ)
  - `IntegerExponentSectionMulEqZeroImpEqZero.lean:25-83` (PROOF-READ)
  - `ToKnownTheoremsOf.lean:7-47`, `WellChosen.lean:22-31` (`PublishedHodgeBundleTheorems`, `HSCore.Quoted`, PROOF-READ)
- **Findings**:
  1. **Statement deviations**: Removes non-existent "at scale $x$"; binds $f = [E:\Q]/2 > 2$ explicitly before using $f$ in $c_0$; states $(e,\mathfrak{o})$-goodness of $Y$ ($e \ge 4$) and compatible core laws (`LawsJ T`); adds \cref{res:A.9.2,res:A.9.6,res:A.9.10} (and \cref{res:P9.S8.R09}) needed by `PublishedHodgeBundleTheorems` and `HSCore.Quoted`; clarifies $(hg)^*$ is the right pullback action.
  2. **False topological claim in Step 4 (line 77)**: TeX states *"Since $F_Y$ is dense in $\C$ (hence Zariski-dense in affine space)"*. A number field $F_Y \subset \C$ need not be topologically dense in $\C$ (e.g., if $F_Y \subset \R$). `ExistsVectorGroupDeterminantsNeZero.lean` uses only that $\operatorname{CharZero} F_Y$ implies $F_Y$ is an infinite subfield of $\C$, hence Zariski-dense in affine space over $\C$.
  3. **Misleading terminology in Step 2(a) (line 67)**: *"with affine quotient $q : X' \to W$ over $F_Y$"* makes projective $W$ sound affine; Lean's `IsAffineQuotient ρ q` means $q : X' \to W$ is a finite $\Gamma$-invariant quotient morphism to a projective $F_Y$-variety $W$ (locally $\operatorname{Spec} R \to \operatorname{Spec} R^\Gamma$). Also explain the bigness step accurately (`2\eta - \chi` is a sum of nef unit weights, while Hodge domination gives $\omega^{\otimes m_1} \otimes A^{-1}$ with a non-zero global section for $A$ ample, making $\delta^{\otimes 2 m_1}$ big).
  4. **Gap in Step 3 (line 72)** & `C.1` clashes: TeX writes $t := c_0 - m_0 \ge 1$ and then immediately "Because $t \ge r$", omitting that $c_0 \ge r + m_0 + 1$ so $c_0 - m_0 \ge r + 1 > r$. Also `d` and `t` clash with `C.1`: avoid `d` (write $\dim(V_Z) = f p_j q_j$) and rename `t` to $s_0$. Clarify $h^{-1} \cdot y_Z$ denotes the inverse-level action on framed points.
- **Exact Fix**: Repair statement hypotheses and classical input citations; in Step 2(a) clarify finite invariant-quotient $q$ to projective $W$ and the `\omega` / `A` bigness step; in Step 3 note `s_0 := c_0 - m_0 \ge r+1 > r`, avoid `d, t`; in Step 4 replace "dense in $\C$" with "an infinite subfield of $\C$, hence Zariski-dense in affine space over $\C$".

---

### 3. `P9.S8.R24.L3` (`GlobalTheory.T.exists_short_integral_vector_of_determinant_bound`)
- **Verdict**: **MAJOR**
- **Lean Evidence**:
  - `ExistsShortIntegralVectorOfDeterminantBound.lean:26-128` (`exists_short_integral_vector`, `exists_short_integral_vector_of_determinant_bound`, PROOF-READ)
  - `ExistsUniformHeightConstant.lean:38-51` (`le_choose`, PROOF-READ)
  - `CardLeOfDetEqZero.lean:91-356` (`card_levelAut_le`, `nonZeroDiv_iff`, `comp_unique`, `exists_nat_step`, `exists_short`, `normW_mul_pull_le`, PROOF-READ)
  - `ShortGeneratorNormComparison.lean:23-119`, `IntegralCuspSlopePowerBound.lean:100-150`, `CoveringDomainLatticeRegularity.lean:26-93` (PROOF-READ)
- **Findings**:
  1. **Statement quantifier error & spurious `x, L_x` (`DEVIATION`)**: In `ExistsShortIntegralVectorOfDeterminantBound.lean:26`, `∃ C : ℝ, 0 ≤ C ∧ ∀ (D : D7) ...` quantifies $C \ge 0$ *before* $D, T, j, Y, e, o, L_\flat, c_1, \tau_{\mathrm{fr}}$, whereas TeX binds $C$ inside them. Also $x$ and $L_x = x^\eps$ do not exist in `L3` at all; $1 \le j \le m$, $[E:\Q] = 2f$, and $(e,\mathfrak{o})$-goodness should be explicit; `o` clashes with `C.1` (rename to $\mathfrak{o}$); clarify even central weight in (ii).
  2. **Proof gaps and wrong `\LeanRef` pointer (`minor` issues combining to `major` with quantifier issue)**:
     - Line 93 claims $c_0 \ge 8 f r + 10$ without showing why (`p_j, q_j \ge 1, p_j+q_j=r \ge 100, f \ge 8` imply $f p_j q_j \ge 792$, so $\binom{f p_j q_j + 1}{2} \ge 8 f r + 10$ via `\LeanRef{GlobalTheory.ShortDet.le\_choose}`). Also note $Z_0 := f r L_\flat \ge 800 \ge 1$.
     - Line 95 does not cite `\cref{res:P9.S8.R08.L2}`~(a) and `\cref{res:P9.S8.R17.L2}`~(b) (`short_generator_norm_comparison`, `covering_domain_lattice_regularity` are already earlier Section 8 units!) and skips how $Z_0^3 \norm{\lambda}_1 + Z_0^5 \le 2 Z_0^9$ (`\norm{\lambda}_1 \le Z_0^5`, $Z_0 \ge 1$).
     - Line 102 uses `n \in \{0, 1, \dots, |S|^2\}` (a `C.1` clash and variable mismatch with `t` earlier in the sentence) and should clarify $(hg) \in S$ in `comp_unique`.
     - Line 104 omits `eq_of_mem_framesOn` / `rdU_eq_zero` explaining why at a frame $z$ on $Z$ generators supported on $Z' \ne Z$ vanish.
     - Line 104 attaches `\LeanRef{GlobalTheory.T.integerExponentSection\_mul\_eq\_zero\_imp\_eq\_zero}` to the non-zero-divisor deduction in `exists_short`; in Lean, `exists_short` (`CardLeOfDetEqZero.lean:316`) actually uses `\LeanRef{GlobalTheory.ShortDet.nonZeroDiv\_iff}` (`CardLeOfDetEqZero.lean:149-161`).
- **Exact Fix**: Hoist $\exists C \ge 0$ before $D, Y, L_\flat, \dots$, remove `x, L_x = x^\eps`, use $\mathfrak{o}, \mathsf{u}, \mathsf{f}$; add `le_choose` justification for $c_0 \ge 8fr+10$, cite `\cref{res:P9.S8.R08.L2,res:P9.S8.R17.L2}`, fix $n/t$ clash, add `eq_of_mem_framesOn` frame uniqueness, and change the `\LeanRef` on line 104 to `GlobalTheory.ShortDet.nonZeroDiv\_iff`.

---

### 4. `P9.S8.R24.L4` (`GlobalTheory.LevelIsometry.keeps_cusp_lattice_norm`)
- **Verdict**: **MINOR**
- **Lean Evidence**: `KeepsCuspLatticeNorm.lean:30-237` (`val_transl_nonneg`, `norm_rdU_transl`, `eLpNorm_right`, `petE_transl`, `keeps_cusp_lattice_norm`, PROOF-READ).
- **Findings**:
  1. **Statement deviation**: Missing `LawsJ T` (compatible core laws), $1 \le j \le m$ (giving $1 \le j < m$), $(e, \mathfrak{o})$ parameters for $Y$, and clarification of "even central weight" (`Even G.2`).
  2. **Proof minor**: Reuses `C.1` reserved $x$ for a frame and $\kappa$ for an adelic element (rename to frame $z$ and $g_{\mathrm{ad}} \in G(\A_f)$); clarify $t_0^{2\mathsf{m}} = z^{\mathsf{m}}$ with $|z|=1$ from weight-$2$ equivariance (`KeepsCuspLatticeNorm.lean:56-79`).
- **Exact Fix**: Add missing hypotheses to statement; avoid `x, \kappa` in proof and make the $t_0^2 = z$ modulus-$1$ argument explicit.

---

### 5. `P9.S8.R24.L5` (`GlobalTheory.T.exists_psi_isTypeLevel_latDeep_eq_latN`)
- **Verdict**: **BLOCKER**
- **Lean Evidence**:
  - `DeepLatticeEqLevelLatticeOfCovers.lean:37-61` (`exists_psi_latDeep_eq_latN_of_covers`, `exists_psi_isTypeLevel_latDeep_eq_latN`, PROOF-READ)
  - `LatticeLevelCharacterBound.lean:193-339` (`exists_root`, `latDeep_eq_latN`, `log_card_le`, PROOF-READ)
  - `CardLeOfDetEqZero.lean:91-117` (`card_levelAut_le`, PROOF-READ)
- **Findings**:
  1. **WRONG Statement (`L5` vs first Lean root)**: `exists_psi_isTypeLevel_latDeep_eq_latN` is a closedness theorem (`CoversCondition`) on `FamHyp` assuming `PublishedHodgeBundleTheorems`, `GramCondition`, and `DeepGoodness` (using `hostN_alt 0`), whereas the TeX states only a pointwise combination of `latDeep_eq_latN` and `log_card_le` (with slightly incomplete `GoodCov` description: omitting $\mathfrak{o} = 391(frL_x)^2$).
  2. **BLOCKER Math Error & False Lean Fabrication in Proof (lines 144--147) and in `evidence.md` (§2 item 3)**:
     - TeX writes: *"Since $[E:\Q] = 2f$ and $p_j + q_j = r$, the $\cO_E$-rank of the underlying lattice gives $|G_{\mathrm{lev}}(Y)| \le M_Y^{(fr)^2}$ (formalized as `\LeanRef{GlobalTheory.ShortDet.card\_levelAut\_le}`), and hence $\log |S| \le (fr)^2 \log M_Y \le 30 (fr)^2 L_x \le 45 (f r L_x)^2$ because $L_x \ge 10 > 1$."*
     - **FALSE!** Because $[E:\Q] = 2f$ and the lattice has $\cO_E$-rank $r$, its $\Z$-rank is $2fr$ (not $fr$!). In `CardLeOfDetEqZero.lean:92`, `card_levelAut_le` literally proves $|G_{\mathrm{lev}}(Y)| \le M_Y^{(2([E:\Q]/2 \cdot r))^2} = M_Y^{(2fr)^2} = M_Y^{4(fr)^2}$. And in `LatticeLevelCharacterBound.lean:309-319`, `log_card_le` rewrites `[E:\Q] = 2f` so `[E:\Q]/2 = f`, leaving $(2fr)^2 = 4(fr)^2$ (NOT $(fr)^2$!) and deducing
       \[
         \log |S| \le 4 (fr)^2 \log M_Y \le 120 (fr)^2 L_x \le 12 (f r L_x)^2 \le 45 (f r L_x)^2
       \]
       using $L_x \ge 10$ (needed precisely because $120 \le 45 \cdot 10$!). The claim in `evidence.md` §2 item 3 that "$[E:\Q]/2 = f$ cancels the factor of $2$" is false.
  3. **Self-contradictory action notation (line 138)**: TeX writes both `h^* F = \chi(h) F` and `(\gamma^* F = \chi(\gamma)^{-1} F)` using `*`, even though in Lean `mem_chiLat` uses `pull h F = \chi(h) • F` while `mem_levEigen_iff_transl` uses `transl \gamma F = \chi(\gamma)^{-1} • F` (`transl \gamma = pull \gamma^{-1}`).
- **Exact Fix**: Restructure `L5` into `(a)` Pointwise (`latDeep_eq_latN` + `log_card_le`, with exact hypotheses for each) and `(b)` Closed family statement (`exists_psi_isTypeLevel_latDeep_eq_latN`, matching the first Lean root); fix the $|G_{\mathrm{lev}}(Y)| \le M_Y^{4(fr)^2}$ / $120(fr)^2 L_x \le 45(frL_x)^2$ calculation; distinguish right pullback $h^*$ from left translation $\gamma_* = (\gamma^{-1})^*$ on line 138; derive `(b)` from `(a)` via `hostN_alt 0`; correct `evidence.md` §2 item 3.

---

### 6. `P9.S8.R24.L6` (`GlobalTheory.CovTop.DescentMaps.mapsCore`)
- **Verdict**: **MINOR**
- **Lean Evidence**:
  - `MapsBoundOfDeepGood.lean:41-88` (`mapsCore`, PROOF-READ)
  - `TwistedTraceEquivariantAndInjectiveOfGroupDet.lean:19-51` (PROOF-READ)
  - `LevPhInjectiveOfLevDetNonZeroDivisor.lean:14-41` (PROOF-READ)
  - `CuspPhMemChiLat.lean:16-41` (PROOF-READ)
  - `SumSqNormWCuspPhLe.lean:16-81` (`hasGram_norm_sum_le`, `sum_sq_normW_cuspPh_le`, PROOF-READ)
  - `CardMulRkKChiLatLeRankW.lean:52-99` (PROOF-READ)
  - `Formalism/HarderNarasimhan/StatementPl.lean:27` (`rkK`, STATEMENT-READ)
- **Findings**: Statement is mathematically `EXACT` against `mapsCore`. Minor improvements needed:
  1. Statement: clarify auxiliary level parameter $A_Y$ coprime to $M_Y$; clarify "even central weight" (`Even G^-.2, Even W.2`); replace `C.1` clashed $n = |S|$ with $N_{\mathrm{map}} = |S|$ (and $b, f, u$ with $b_0, \mathsf{f}, \mathsf{u}$); state $\rk_{\cO_{F_Y}}(L_\chi) := \dim_{F_Y}\operatorname{span}_{F_Y}(L_\chi)$ and $\rk_{F_Y} S_{G^+}(Y) := \dim_{F_Y} S_{G^+}(Y)$.
  2. Proof: fix "changing variables $g \mapsto g k^{-1}$" (replace `k` (`C.1` clash) by `s`, and write "substituting $g' = g s$"); clarify in (2) and (4) that computations take place inside the commutative section algebra containing $S_G(Y)$ and $S_W(Y)$ (`secRing`); in (3) note conjugation invariance of $\norm{\cdot}_\sigma$ alongside `HasGram` and $|S| \ge 1$; in (4) replace $\rk \le \dim\operatorname{span}$ by equality from the definition of $\rk_{\cO_{F_Y}}$ (`rkK`) and note $\chi(g) \ne 0$ when dividing to get $M^T (F_h) = 0$.
- **Exact Fix**: Apply the notation cleanups and proof clarifications above.

---

### 7. `P9.S8.R24` (`GlobalTheory.CovTop.DescentMaps.covering_descent_maps_compatible_alt`)
- **Verdict**: **BLOCKER**
- **Lean Evidence**:
  - `CoveringDescentMapsCompatible.lean:27-118` (`covering_descent_maps_compatible_alt`, PROOF-READ)
  - `LiftLambdaBound.lean:17-53` (`RowsTAlt`, `EventuallyAtAllPoints`, `LiftsCondition`, `CoversCondition`, `GramCondition`, `DeepGoodness`, `SizeCondition`, `FlatDegreeCondition`, `MapsCondition`, PROOF-READ)
  - `ParamsHeightRankConstant.lean:138-162` (`FamP.Large`, `Closed`, PROOF-READ)
  - `CovolXOfCovol.lean:53-136, 161-162` (`GramAt`, `SizeAt`, `DeepGoodAt`, `MapsAt`, `FlatDegAt`, `GoodCov`, `RecTied`, PROOF-READ)
  - `TupleReadBaseTupleEqFamily.lean:503-508` (`FamHyp`, STATEMENT-READ)
  - `HostN.lean:13-38`, `HostBoundHolds.lean:37-136`, `SizesOfCover.lean:26-124`, `SizesOfCoverStatement.lean:19-20` (`hostN_alt`, `size_bounds_for_family_alt`, PROOF-READ)
- **Findings**:
  1. **Unbound variable $C$ & misstated `(c)` (`WRONG` / `BLOCKER`)**: Hypothesis `(c)` includes `$(x^{A_0})^{2C+200} \le b$` where `C` is completely undefined in the statement of `P9.S8.R24` (it leaked from the proof's constant `C` in `L3`!). Moreover, `(x^{A_0})^{2C+200} \le b` is NOT assumed in Lean; it is proved unconditionally by `hostN_alt (2*C + 200)`. And the parenthetical inequalities listed in `(c)` (`L_x \ge 10`, `\log M_Y \le 30 L_x`, ..., `(fr L_x)^{12} \le P_*`) are conclusions proved from `SizeCondition` (`SizeAt`) + `HostNum` via `size_bounds_for_family_alt`, not the definition of `SizeCondition`.
  2. **False conclusion parameters (`WRONG` / `BLOCKER`)**: TeX states `closed on \clsA (with \eps_1 = 1 and zero threshold)` and omits both the largeness threshold $K$ (`Fam.Large K \CH`) and $\CH$. In Lean, `MapsCondition` is `Closed FamHyp ...`: the $\eps_1$ produced by `Closed.imp ((((hT.and hS).and hH).and hDG).and hFD)` is the *minimum* of $\eps_1$ across `GramCondition`, `DeepGoodness`, `SizeCondition`, `FlatDegreeCondition`, and `hostN_alt` (NOT $1$), and the `K`-largeness threshold is the combined threshold from `Closed.and` (NOT "zero threshold": the `0` on line 42 of `CoveringDescentMapsCompatible.lean` is only the unused inner `C` parameter of `LiftsCondition`!).
  3. **Missing quantifiers & inaccurate hypotheses (`WRONG`)**: Conclusion omits $x > \xF$, $\iota \in I(x)$, and the realised-point conditions `RowsTAlt` (point compatibility together with core-field size and series ties, matching `P9_S9_d.tex`). Classical inputs miss \cref{res:A.9.2,res:A.9.5,res:A.9.6,res:A.9.10} (and \cref{res:P9.S8.R09}). Hypothesis (a) should accurately describe `GramCondition` (`GramAt`); (b) should include positive rank at $\kappa_j - c_0\eta$, finite non-empty $\operatorname{Comp}(Y)$, and component goodness at $u_M$ (`DeepGoodAt`); (d) should state `FlatDegreeCondition` (existence of flat lines at $-\operatorname{flatDegVal}(\log\Om)$, whereas $|c_1| \le 9r L_x$ follows from `(c)` via `size_bounds_for_family_alt`). Uses `C.1` reserved $o, n, z$.
  4. **Proof defects**: Depends on the buggy statement and its spurious `(x^{A_0})^{2C+200} \le b` assumption; omits explaining why $\eps_1, K$ come from intersecting the closed hypotheses (while the outer `LiftsCondition` constant is $0$), why $c_1 = -\operatorname{flatDegVal}(\log\Om)$ matches $|c_1| \le 9r L_x$, why $p_j, q_j \ge 1$ and $2 < [E:\Q]/2$ hold, and why $\kappa_j$ has even central weight ($n_V$ even).
- **Exact Fix**: Rewrite `P9.S8.R24` statement and proof cleanly to match `covering_descent_maps_compatible_alt` (`MapsCondition` / `Closed FamHyp`), `SizeAt`, `GramAt`, `DeepGoodAt`, `FlatDegAt`, `hostN_alt`, and `size_bounds_for_family_alt`, using $N_{\mathrm{map}}$, $\mathfrak{o}$, and $z_0$ without any unbound variables or `C.1` clashes.

---

## Pre-Repair Tallies
- **Blockers found**: `2` (`P9.S8.R24.L5`, `P9.S8.R24`)
- **Majors found**: `3` (`P9.S8.R24.L1`, `P9.S8.R24.L2`, `P9.S8.R24.L3`)
- **Minors found**: `2` (`P9.S8.R24.L4`, `P9.S8.R24.L6`)
- **Non-EXACT statements**: `6` (`2` `WRONG`: `P9.S8.R24.L5`, `P9.S8.R24`; `4` `DEVIATION`: `P9.S8.R24.L1`--`L4`)
- **Unresolved items**: None (all steps traced directly in the Lean formalization).
