# Referee Review of `P5_S1_a.tex` (`P5.S1.R01`–`P5.S1.R16`)

This review covers `E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex` and its companion `E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.evidence.md`, comprising the 16 units `P5.S1.R01`–`P5.S1.R16` of Part V, Section 1 (*"CM periods: the Chowla--Selberg formula in the form used"*) of `E:/Riemann Hypothesis/paper/blueprint/results_part5.jsonl` in file order.

## STATEMENT AUDIT

Every numbered result in `P5_S1_a.tex` (16 results; there are no split lemmas) was checked against the first Lean root on its `\Lean` line and all supporting Lean definitions/structures. Verdicts below reflect the pre-repair draft.

| Result ID | First Lean root | Verdict | What differed |
|---|---|---|---|
| `P5.S1.R01` | `GlobalTheory.IsKroneckerChar` | `EXACT` | Exact match. `n : ℕ, Odd n` in Lean forces $N_0 \ge 1$ odd; `IsIdealClassPoint` and `latticeLogPeriod` (`ZLattice.covolume`, `60 G_4`, `140 G_6`) match verbatim. (Minor C.1/exposition polish in `R01.rem`.) |
| `P5.S1.R02` | `GlobalTheory.dedekindZeta_eq_mul_LFunction` | `EXACT` | Mathematically exact (`[NeZero d]`, `finrank ℚ K = 2`, `discr K = -d`, `IsKroneckerChar χ`, `1 < s.re`, plus `idealCount_eq_sum` in `(i)`). Uses subscripted reserved letter $r_\Kd$ (Blueprint C.1.1; rename to $\mathcal{I}_\Kd$). |
| `P5.S1.R03` | `GlobalTheory.dedekindZeta_eq_sum_realEisenstein` | `EXACT` | Exact match (`d > 4`, real `s > 1`, `IsIdealClassPoint`). |
| `P5.S1.R04` | `GlobalTheory.tendsto_realEisenstein_sub_pole` | `EXACT` | Exact match (`τ : UpperHalfPlane`, real limit $s \to 1^+$). |
| `P5.S1.R05` | `GlobalTheory.LFunction_one_and_mean_log_eta` | `EXACT` | Exact match across `LFunction_one_and_mean_log_eta`, `chowla_selberg_eta`, `chowla_selberg_lattice`, `chowla_selberg_discriminant`. |
| `P5.S1.R06` | `Formalism.MainNotions.TaylorLogMetric.eisG` | `EXACT` | Exact match. Explicitly records non-summable $= 0$ and $\inf\emptyset = 0$, unfolds `D7.host` from `P3.S4.R02`, and defines `eisG`, `g2`, `g3`, `discr`, `area`, `lamOf`, `IsCurveIdeal`, and the twelfth-root / curve-lattice condition. |
| `P5.S1.R07` | `GlobalTheory.CurveLattice.lattice_of_curve` | `EXACT` | Exact match; properly unfolds `Crv` (`IsCurveIdeal ∧ IsDiscriminantTwelfthRootOfIdealLattice`) and drops the unused hypothesis `admG1 D` (`_`). |
| `P5.S1.R08` | `GlobalTheory.T.latticeInvariants_periodPair_dictionary` | `DEVIATION` | Lean's `latticeInvariants_periodPair_dictionary` includes the conjunct `∀ z, z ∉ Λ → wpF Λ z = L.weierstrassP z ∧ wpD Λ z = L.derivWeierstrassP z` (`StandardLatticesGL3.wpF`, `wpD`), which is omitted from the statement of `R08(i)` even though the proof of `R08(i)` invokes $\wp_L, \wp'_L$ undefined. (`lamConj` is validly generalized to arbitrary $\Delta(\Lambda)\ne 0$, $g_2,g_3\in M$.) |
| `P5.S1.R09` | `GlobalTheory.lattice_cm_eq_ideal_and_covolume` | `EXACT` | Exact match (`∀ b ∈ 𝔟, IsIntegral ℤ (x * b)` is equivalent to $x\mathfrak{b}\subseteq\cO_\Kd$). Minor clarity in `(iii)`: specify $c\in\C^\times$. |
| `P5.S1.R10` | `GlobalTheory.CMCurves.finite_latticeJ` | `EXACT` | Exact match (`finite_latticeJ` and `isIntegral_latticeJ`). |
| `P5.S1.R11` | `GlobalTheory.CMData.exists_field` | `EXACT` | Exact match (`CMData.exists_field` + `exists_field_cm_curves_unit_discriminant` giving $\Delta(W_I)=1$ + existence of $L'$ via `R08(ii)`). |
| `P5.S1.R12` | `GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family` | `DEVIATION` | Two typos in the statement: (1) L408 `(i)` writes `v \circ \operatorname{Spec}(\rho'[T])` instead of `v \circ \operatorname{Spec}(\rho'[T]/(T^2))` (`IsLieBasis.epsR` is `Spec(DualNumber R)`); (2) L415 `(iii)` writes `\im H : \Lambda'\times\Lambda'\xrightarrow{\sim}\Z`, misusing `\xrightarrow{\sim}` on a bilinear pairing rather than stating it is a unimodular symplectic alternating form (inducing `\Lambda'\xrightarrow{\sim}\Hom_\Z(\Lambda',\Z)`). |
| `P5.S1.R13` | `GlobalTheory.CommonField.exists_field` | `EXACT` | Exact match (`CommonField.exists_field`, `DefinedOver`, `PeriodMean.integral_and_conj`). |
| `P5.S1.R14` | `GlobalTheory.sum_log_norm_embedding_eq_finrank_mul_log_absNorm` | `EXACT` | Exact match (`sum_log_norm_embedding_eq_finrank_mul_log_absNorm`, `sum_log_norm_unit`). |
| `P5.S1.R15` | `GlobalTheory.mean_log_covolume_eq_mean_classGroup` | `EXACT` | Exact match. Minor wording slip at L483 (`C\in\mathrm{Cl}(\cO_\Kd)` `(of order $h=...$)` should read `(where $h=...$)`). |
| `P5.S1.R16` | `GlobalTheory.PeriodMean.mean_log_area` | `EXACT` | Exact match across `(a)` (`mean_log_area`) and `(b)` (`mean_log_period`, dropping unused `admG1 D` and identifying `chK D` via quadratic reciprocity). |

---

## SUMMARY & TALLIES (PRE-REPAIR)

- **Completeness & Ordering**: All 16 units (`P5.S1.R01`–`P5.S1.R16`) are present in exact `results_part5.jsonl` file order, with `\label{res:P5.S1.RXX}`, `\Origin{...}`, and `\Lean{...}` lines. There are 0 Ledger remarks (all `Origin F` units are proved, `Origin C` cited to Appendix A, `Origin R` reduced cleanly).
- **Statement Audit**: 14 `EXACT`, 2 `DEVIATION` (`P5.S1.R08`, `P5.S1.R12`), 0 `WRONG`, 0 `NOT CHECKED`. Zero Lean identifiers or census labels appear in running text.
- **Unit Review Tallies (pre-repair)**:
  - **Blockers**: `0`
  - **Majors**: `5` (`P5.S1.R05`, `P5.S1.R07`, `P5.S1.R08`, `P5.S1.R12`, `P5.S1.R13`)
    1. `P5.S1.R05`, `P5.S1.R07`, `P5.S1.R08`: **$(2\pi)^{12}$ inconsistency with `Conventions` (L9)**: `Conventions` defines $\Delta_{\mathrm{mod}}(\tau)=(2\pi)^{12}\eta(\tau)^{24}$, which is $\Delta(\Z\tau+\Z)$. Yet L199 (`R05`), L250 & L256 (`R07`), and L282 & L290 (`R08`) treat $\Delta_{\mathrm{mod}}$ as $\eta^{24}$ or duplicate $(2\pi)^{12}$ (giving $(2\pi)^{24}$ at L199/L250/L256/L282 and $(2\pi)^{-12}j(L_0)$ for $j_{\mathrm{mod}}(\tau)$ at L290).
    2. `P5.S1.R08`: Statement `DEVIATION` (missing $\wp_L,\wp'_L$ series clause) + two $(2\pi)^{12}$ errors in the proof (L282, L290).
    3. `P5.S1.R12`: Statement `DEVIATION` (two typos in `(i)` and `(iii)`) + **inverted isomorphism at L429**: writes $\Phi_s^{-1}\circ\mathrm{ex}(z)=w'z$ when $d(\mathrm{ex})_0(w')=v_s=d(\Phi_s)_0(1)$ means $\mathrm{ex}^{-1}\circ\Phi_s(z)=w'z$, mapping $L_s$ onto $\Lambda'=w'L_s$ (the inverse would yield $\Lambda'=(w')^{-1}L_s$).
    4. `P5.S1.R13`: **Gap in specialisation argument at L450**: claims an arbitrary $\Bbbk$-homomorphism $R_0\to\overline{\Bbbk}\subset\C$ produces $K_\beta$ fixing $\beta$, ignoring that a $\Bbbk$-homomorphism need not fix elements of $\overline{\Bbbk}\setminus\Bbbk$ (e.g. $i\mapsto -i$). Must first deduce $\beta$ is algebraic over $\Bbbk$ from countability of $\Hom(P_{1,\C},P_{2,\C})$ and uncountability of $\C$, and then specialise $R_0\to\overline{\Bbbk}\subset\C$ over $\Bbbk(\beta)$ via the Nullstellensatz so that $\sigma(\beta)=\beta$ (matching `SpecialisationNumberFieldAndCountableValues.lean`).
  - **Minors**: `9` (`P5.S1.R01`, `P5.S1.R02`, `P5.S1.R03`, `P5.S1.R06`, `P5.S1.R09`, `P5.S1.R10`, `P5.S1.R11`, `P5.S1.R15`, `P5.S1.R16`).
  - **Correct**: `2` (`P5.S1.R04`, `P5.S1.R14`).
- **`\LeanRef` Audit (all 10 distinct declarations verified via `sig` & `src`)**:
  All 11 inline uses (10 distinct declarations) exist in the Lean archive, match their usage, and are genuinely routine:
  1. `GlobalTheory.QuadraticZeta.discr_eq` (`ExistsIsKroneckerCharOfDiscr.lean:23-41`) — `PROOF-READ`.
  2. `GlobalTheory.QuadraticZeta.exists_ringHom` (`ExistsIsKroneckerCharOfDiscr.lean:42-61`) — `PROOF-READ`.
  3. `GlobalTheory.LatticeInvariants.area_eq` (`LatticeInvariantsPeriodPairDictionary.lean:61-91`) — `PROOF-READ`.
  4. `GlobalTheory.LatticeInvariants.discrete_of_eisG_ne_zero` (`LatticeInvariantsPeriodPairDictionary.lean:94-116`) — `PROOF-READ`.
  5. `GlobalTheory.LatticeInvariants.discr_of_cyclic` (`LatticeInvariantsPeriodPairDictionary.lean:131-143`) — `PROOF-READ`.
  6. `GlobalTheory.exists_scale_of_j_eq` (`LatticeDeterminedByInvariants.lean:55-91`, used twice in `R08`) — `PROOF-READ`.
  7. `GlobalTheory.HasRationalTorsion.exists_splitCurve_sq` (`HasRationalTorsionIffMemRange.lean:327-350`) — `PROOF-READ`.
  8. `GlobalTheory.HasRationalTorsion.exists_deuringCurve` (`HasRationalTorsionIffMemRange.lean:185-228`) — `PROOF-READ`.
  9. `GlobalTheory.HasRationalTorsion.exists_pow_twelve_eq_Δ` (`HasRationalTorsionIffMemRange.lean:351-370`) — `PROOF-READ`.
  10. `GlobalTheory.IsIdealClassPoint.exists_lattice_eq` (`LogPiSubMeanLogLatticeNormDisc.lean:10-54`) — `PROOF-READ`.
- **Blueprint Rules & Conventions (W1–W12, C.1–C.4)**:
  - All macros conform to `macros.tex`; British spelling used throughout; no em-dashes; all downstream cross-references (`P5_S1_b.tex`, `P6_S2.tex`, `P6_S7_a.tex`, `P7_S5_e.tex`, `P13_S2_a.tex`, `P13_S4_b.tex`) match labels and semantics.
  - Reserved letters (C.1.1): bare `o(s-1)` at L187 (`R05`) and subscripted `r_\Kd` (`R02`, L43–87) should be eliminated (`\mathcal{I}_\Kd` and an explicit limit decomposition without little-$o$). Subscripted indices (`n_1, n_2`, `q_\tau`, `a_i, b_i`, `r_W, s_W, t_W, u_W`, `x_0, y_0`) and $d$ (discriminant), $j$ ($j$-invariant) carry no ambiguity.
- **Pre-repair Build Verification**:
  `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex" --name P5_S1_a_ref`
  - Status: **OK**, `pages=24`, `undefined references (expected for other sections): 20`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 10pt)`.

---

## UNIT-BY-UNIT REVIEW

### `P5.S1.R01` — Verdict: `minor`
- **Statement**: `EXACT`. `GlobalTheory.IsKroneckerChar` (`ExistsIsKroneckerCharOfDiscr.lean:388-390`, `READ (body)`), `GlobalTheory.IsIdealClassPoint` (`DedekindZetaEqSumRealEisenstein.lean:66-69`, `READ (body)`), `GlobalTheory.latticeLogPeriod` (`DedekindZetaEqSumRealEisenstein.lean:183-185`, `READ (body)`), `exists_isIdealClassPoint` (`77-82`, `PROOF-READ`), `exists_lattice_eq_mul_tau` (`ExistsVariableChangeEqLatticeCurve.lean:37-63`, `PROOF-READ`). Note every `n : ℕ` with `Odd n` satisfies $n \ge 1$.
- **Proof/Remark (`R01.rem`)**:
  - **Minor (L36)**: State why $\sigma$ is non-real ($\operatorname{disc}\Kd=-d<0$) and briefly justify $g_2(L)^3-27g_3(L)^2\ne 0$ (namely $\Delta(L)=\omega^{-12}\Delta_{\mathrm{mod}}(\tau)=(2\pi/\omega)^{12}\eta(\tau)^{24}\ne 0$ for $\tau\in\mathbb{H}$, proved in \cref{res:P5.S1.R08}~(i)), instead of stating it bare before `R08`.
- **Exact fix**: Clarify those two parenthetical justifications in `res:P5.S1.R01.rem` (L36).

### `P5.S1.R02` — Verdict: `minor`
- **Statement**: `EXACT` mathematically (`GlobalTheory.dedekindZeta_eq_mul_LFunction`, `ExistsIsKroneckerCharOfDiscr.lean:507-525`, `PROOF-READ`). Checking `-d < 0`: Lean uses `hD : discr K = -d`, `[NeZero d]`, `h2 : finrank ℚ K = 2`, matching $d\ge 1$. Both `(i)` (`idealCount_eq_sum`, `353-372`, `PROOF-READ`) and `(ii)` match.
- **Proof**: Every computation verified against `idealCount_prime_mul` (`239-315`), `roots_cases` (`101-134`), `eq_ker_or` (`217-236`), `discr_eq` (`23-41`), `exists_ringHom` (`42-61`) — all `PROOF-READ`. Notice $(d+2)^2-1\equiv d^2-1\pmod{16}$ for $d\equiv 3\pmod 4$ is exact, and both `\LeanRef`s exist and are routine.
- **Minors**:
  1. **C.1.1 reserved letter `r` (L43, 45, 75–83, 87)**: Replace $r_\Kd(N)$ with $\mathcal{I}_\Kd(N)$ so reserved $r$ is not overloaded. (Verified no other section in `paper/tex/sections/*.tex` uses $r_\Kd$ or cites `P5.S1.R02`.)
  2. **Type slip in proof (L71)**: `(e_1-\varphi(e_1))(e_1-\varphi'(e_1))\in\mathfrak{P}` multiplies an element of $\cO_\Kd$ by $\varphi(e_1)\in\F_p$. Fix by lifting $\varphi(e_1),\varphi'(e_1)\in\F_p$ to integers $c_0,c'_0\in\Z$ so $(e_1-c_0)(e_1-c'_0)\in p\cO_\Kd\subseteq\mathfrak{P}$, forcing $e_1-c_0\in\mathfrak{P}$ (hence $\ker\varphi\subseteq\mathfrak{P}$, so $\mathfrak{P}=\ker\varphi$ by maximality) or $e_1-c'_0\in\mathfrak{P}$.
- **Exact fix**: Rename $r_\Kd \to \mathcal{I}_\Kd$ throughout `R02` and introduce integer lifts $c_0, c'_0 \in \Z$ at L71.

### `P5.S1.R03` — Verdict: `minor`
- **Statement**: `EXACT`. `GlobalTheory.dedekindZeta_eq_sum_realEisenstein` (`DedekindZetaEqSumRealEisenstein.lean:83-116`, `PROOF-READ`), `absNorm_eq_of_image` & `hasSum_ideal_of_image` (`ExistsBasisEmbedding.lean:203-247`, `PROOF-READ`).
- **Proof**: Computations verified: $(2x_0+T_0y_0)^2+d y_0^2=4$ with $d>4$ forces $y_0=0, x_0=\pm 1$; $\mathrm{N}\mathfrak{a} = 2\abs{\omega}^2\im(\tau)/\sqrt{d}$ and factor $1/2$ from $\cO_\Kd^\times=\{\pm 1\}$ match.
- **Minor (L108)**: Add one phrase justifying why the $\Q$-change-of-basis determinant between $(1,e_1)$ and a $\Z$-basis $(v_0,v_1)$ of fractional ideal $\mathfrak{a}$ equals $\pm\mathrm{N}\mathfrak{a}$ (write $\mathfrak{a}=m_0^{-1}I_0$ with $m_0\in\Z_{\ge 1}$ and integral $I_0\subseteq\cO_\Kd$, where $[\cO_\Kd:I_0]=\mathrm{N}I_0$ and multiplication by $m_0^{-1}$ scales the determinant by $m_0^{-2} = (\mathrm{N}(m_0\cO_\Kd))^{-1}$).
- **Exact fix**: Add that parenthetical justification at L108.

### `P5.S1.R04` — Verdict: `correct`
- **Statement**: `EXACT`. `GlobalTheory.tendsto_realEisenstein_sub_pole` (`TendstoRealEisensteinSubPole.lean:352-375`, `PROOF-READ`). Matches `res:A.8.1`~(a) and Lang/Siegel (`-2\pi\log(\sqrt{y}\abs{\eta(\tau)}^2) = -\pi\log y - 2\pi\log\abs{\eta(\tau)}^2`).
- **Proof & Remark**: Clean reduction to `res:A.8.1` with accurate summary of the real-variable proof in `res:P5.S1.R04.rem`.

### `P5.S1.R05` — Verdict: `major`
- **Statement**: `EXACT`. `GlobalTheory.LFunction_one_and_mean_log_eta` (`DedekindZetaEqSumRealEisenstein.lean:117-155`, `PROOF-READ`), `chowla_selberg_eta` (`222-244`, `PROOF-READ`), `chowla_selberg_lattice` (`250-258`, `PROOF-READ`), `chowla_selberg_discriminant` (`259-288`, `PROOF-READ`), `compare_expansions` (`14-61`, `PROOF-READ`), `latticeLogPeriod_eq` (`198-209`, `PROOF-READ`).
- **Proof**:
  - **Major (L199)**: Writes $g_2(L_C)^3-27g_3(L_C)^2=(2\pi/\omega_C)^{12}\Delta_{\mathrm{mod}}(\tau_C)$ with $\Delta_{\mathrm{mod}}(\tau_C)=(2\pi)^{12}\eta(\tau_C)^{24}$. Under `Conventions` (L9), that equals $(2\pi)^{24}\omega_C^{-12}\eta(\tau_C)^{24}$ and contradicts L204's $12\log(2\pi)$. The correct formula is $\omega_C^{-12}\Delta_{\mathrm{mod}}(\tau_C) = (2\pi/\omega_C)^{12}\eta(\tau_C)^{24}$.
  - **Minor (L187)**: Uses bare reserved letter `o(s-1)` in `(s-1)\zeta(s) = 1+\gamma(s-1)+o(s-1)`. Replace by the direct algebraic decomposition $\zeta(s)L(s,\chi)-\frac{L(1,\chi)}{s-1} = \bigl(\zeta(s)-\frac{1}{s-1}\bigr)L(s,\chi)+\frac{L(s,\chi)-L(1,\chi)}{s-1} \to \gamma L(1,\chi)+L'(1,\chi)$ and $\frac{c_d^s}{2}A(s)-\frac{c_d}{2}\frac{h\pi}{s-1} = \frac{c_d^s}{2}\bigl(A(s)-\frac{h\pi}{s-1}\bigr)+h\pi\,\frac{c_d^s/2-c_d/2}{s-1}\to\frac{c_d}{2}(C_0+h\pi\log c_d)$, avoiding $o$ altogether.
- **Exact fix**: Fix L199 to $\omega_C^{-12}\Delta_{\mathrm{mod}}(\tau_C)=(2\pi/\omega_C)^{12}\eta(\tau_C)^{24}$ and replace $o(s-1)$ at L187 with the explicit difference quotient limit.

### `P5.S1.R06` — Verdict: `minor`
- **Statement**: `EXACT`. `Formalism.MainNotions.TaylorLogMetric.eisG` (`IsDiscriminantTwelfthRootOfIdealLattice.lean:41-43`, `READ (body)`), `g2` (`44-45`), `g3` (`46-47`), `discr` (`48-49`), `area` (`50-52`), `lamOf` (`53-55`), `IsCurveIdeal` (`56-58`), `IsDiscriminantTwelfthRootOfIdealLattice` (`59-60`). Accurately unfolds Lean conventions (`0` when non-summable; `inf \emptyset = 0`).
- **Minor (L229)**: Replace meta-comment `"and the formalization refers to the pair $(\mathfrak{c},\delta)$ as satisfying the curve-lattice condition"` with mathematical terminology `"and we say that $(\mathfrak{c},\delta)$ satisfies the \emph{curve-lattice condition}"`.
- **Exact fix**: Update L229 wording.

### `P5.S1.R07` — Verdict: `major`
- **Statement**: `EXACT`. `GlobalTheory.CurveLattice.lattice_of_curve` (`IdealPeriodLatticeOfCurveDatum.lean:136-158`, `PROOF-READ`). Unfolds `Crv` and omits the unused `admG1 D` (`_`) hypothesis.
- **Proof**:
  - **Major (L250, L256)**: Duplicates $(2\pi)^{12}$ just like `R05`: writes $(2\pi/\omega)^{12}\Delta_{\mathrm{mod}}(\tau)$ (L250) and $(2\pi/(\delta\omega))^{12}\Delta_{\mathrm{mod}}(\tau)$ (L256). Under `Conventions` ($\Delta_{\mathrm{mod}}=(2\pi)^{12}\eta^{24}$), these must be $\omega^{-12}\Delta_{\mathrm{mod}}(\tau)=(2\pi/\omega)^{12}\eta(\tau)^{24}$ and $(\delta\omega)^{-12}\Delta_{\mathrm{mod}}(\tau)=(2\pi/(\delta\omega))^{12}\eta(\tau)^{24}$.
  - **Minor (L248)**: Briefly note $d\equiv 7\pmod{16}$ prime implies $d\equiv 3\pmod 4$ and squarefree, so $\operatorname{disc}\Kd=-d$.
- **Exact fix**: Correct L250 and L256 and add the squarefree remark at L248.

### `P5.S1.R08` — Verdict: `major`
- **Statement**: `DEVIATION`. `GlobalTheory.T.latticeInvariants_periodPair_dictionary` (`LatticeInvariantsPeriodPairDictionaryStatement.lean:8-10`, `STATEMENT-READ`, proof `LatticeInvariantsPeriodPairDictionary.lean` + `LatticeDeterminedByInvariants.lean`, `PROOF-READ`), `Formalism.MainNotions.TaylorLogMetric.lamConj` (`IsDiscriminantTwelfthRootOfIdealLattice.lean:125-128`, `READ (body)`), `GlobalTheory.Glob.area_lamConj_pos` (`ExistsPowPrincipalFractionalIdeal.lean:89-95`, `PROOF-READ`).
  - Lean's `latticeInvariants_periodPair_dictionary` also asserts for every $z\notin\Lambda$ (here $z\in\C\setminus L$) that `wpF Λ z = L.weierstrassP z` and `wpD Λ z = L.derivWeierstrassP z` (`StandardLatticesGL3.wpF`, `wpD`, `LatticeInvariants.wpF_eq`, `wpD_eq`). The statement of `R08(i)` omits this, leaving $\wp_L, \wp'_L$ undefined when invoked in the proof of `(i)`.
- **Proof**:
  - **Major (L282)**: Writes $\Delta(L)=(2\pi/\omega)^{12}(2\pi)^{12}\eta(\tau)^{24}$ — spurious extra factor $(2\pi)^{12}$! Should be $\omega^{-12}\Delta_{\mathrm{mod}}(\tau)=(2\pi/\omega)^{12}\eta(\tau)^{24}$.
  - **Major (L290)**: Writes $j_{\mathrm{mod}}(\tau)=E_4(\tau)^3/\Delta_{\mathrm{mod}}(\tau)$ while calling $\Delta_{\mathrm{mod}}$ the weight-$12$ normalised cusp form, and then asserts $j(L_0)=j_{\mathrm{mod}}(\tau)$ for $L_0=\Z\tau+\Z$. Under `Conventions` (L9), $\Delta_{\mathrm{mod}}(\tau)=(2\pi)^{12}\eta(\tau)^{24}=\Delta(\Z\tau+\Z)$, whereas $12g_2(\Z\tau+\Z)=(2\pi)^4 E_4(\tau)$, so $j(\Z\tau+\Z)=E_4(\tau)^3/\eta(\tau)^{24} = (2\pi)^{12}E_4(\tau)^3/\Delta_{\mathrm{mod}}(\tau)$, off by $(2\pi)^{12}$ from L290's formula! Define $\Delta_0(\tau):=\eta(\tau)^{24}=(2\pi)^{-12}\Delta_{\mathrm{mod}}(\tau)$ as the normalised weight-$12$ cusp form, set $j_{\mathrm{mod}}(\tau)=E_4(\tau)^3/\Delta_0(\tau)$ and $h_0(\tau)=1/(E_4(\tau)^3-c\,\Delta_0(\tau))$, and give the one-line argument why $h_0$ cannot exist ($\Delta_0 h_0$ is $\mathrm{SL}_2(\Z)$-invariant, holomorphic on $\mathbb{H}$, and tends to $0$ as $\im\tau\to\infty$, hence vanishes identically by the maximum modulus principle, contradicting $\Delta_0 h_0\ne 0$).
  - **Minors in `(i)` (L288)**: (a) Prove convergence ($O(\abs{w}^{-3})$) and the Weierstrass differential equation $\wp'_L{}^2=4\wp_L^3-g_2(L)\wp_L-g_3(L)$ for the newly included $\wp_L,\wp'_L$ statement; (b) justify matching the sign $\wp'_{L'}(w_0)=\wp'_L(z_0)$ via oddness of $\wp'_{L'}$ and evenness of $\wp_{L'}$ ($w_0\mapsto -w_0$, or noting $\wp'_L(\omega_1/2)=0$); (c) clarify that $\C\setminus(L\cup(L'-c_0))$ is open and connected because $L\cup(L'-c_0)$ is discrete/countable; (d) clarify $\Lambda'\ne\{0\}$ in the cyclic rank check ($\Delta(\Lambda')=\Delta(L)\ne 0$ whereas $\Delta(\{0\})=0$).
  - Note: all five `\LeanRef`s in `R08` (`area_eq`, `discrete_of_eisG_ne_zero`, `discr_of_cyclic`, and two calls to `exists_scale_of_j_eq`) were checked by `src` and are routine.
- **Exact fix**: Add the $\wp_L,\wp'_L$ series definition and identification to `R08(i)`, fix L282, introduce $\Delta_0(\tau)=\eta(\tau)^{24}$ at L290 with the maximum-principle proof, and incorporate the minors in `(i)`.

### `P5.S1.R09` — Verdict: `minor`
- **Statement**: `EXACT`. `GlobalTheory.lattice_cm_eq_ideal_and_covolume` (`LatticeCmEqIdealAndCovolume.lean:208-276`, `PROOF-READ`), `exists_isHomothetic_of_mk0_eq` (`MeanLogCovolumeEqMeanClassGroup.lean:172-208`, `PROOF-READ`), `embedding_eq_or_eq_conjugate` (`115-126`, `PROOF-READ`).
- **Minors**:
  1. **(L313, `(iii)`)**: Write `$L=c\,\sigma(\mathfrak{a})$ ($c\in\C^\times$)` explicitly in `(iii)` so `c` is bound inside `(iii)` as well as `(i)`.
  2. **(L328–329, proof of `(ii)`)**: Add one phrase explaining why the change-of-basis determinant from $(\beta_0,\beta_1)$ of $\cO_\Kd$ to $(v'_0,v'_1)$ of fractional ideal $I$ has absolute value $\mathrm{N}I$ (writing $I=m_0^{-1}I_0$ as in `R03`).
- **Exact fix**: Add `($c\in\C^\times$)` at L313 and the fractional-ideal determinant remark at L329.

### `P5.S1.R10` — Verdict: `minor`
- **Statement**: `EXACT`. `GlobalTheory.CMCurves.finite_latticeJ` (`ExistsFieldCmCurvesUnitDiscriminant.lean:151-168`, `PROOF-READ`), `isIntegral_latticeJ` (`100-116`, `PROOF-READ`), `isIntegral_modularJ_of_ringOfIntegers` (`ModularJExpansionAndPolynomialAndIsIntegral.lean:297-313`, `PROOF-READ`).
- **Minor (L354, `R10.rem`)**: Awkward phrasing `"over representatives $A\in M_2(\Z)$ of a fixed non-square determinant $D_0>0$ fixed by a matrix stabilising~$\tau$"` confuses which matrix is fixed. Should read `"over $\mathrm{SL}_2(\Z)$-coset representatives $A\in M_2(\Z)$ of a fixed non-square determinant $D_0>0$, chosen so that one representative stabilises~$\tau$"`.
- **Exact fix**: Clarify the wording of `res:P5.S1.R10.rem` at L354.

### `P5.S1.R11` — Verdict: `minor`
- **Statement**: `EXACT`. `GlobalTheory.CMData.exists_field` (`ExistsCmCurvesOfWeierstrassCurves.lean:77-105`, `PROOF-READ`) and `exists_field_cm_curves_unit_discriminant` (`ExistsFieldCmCurvesUnitDiscriminant.lean:173-240`, `PROOF-READ`).
- **Proof**: All algebra in Step 1 (`ExistsIntegralModelOfForms.lean:77-170`, `PROOF-READ`; `HasRationalTorsionIffMemRange.lean`, `PROOF-READ`) was re-verified (monic equations for $16PQ$, $4(P+Q)$, $A_0^2$, $27B_0$, saturation parameters $r_W, s_W, t_W, U_W$, and all three `\LeanRef`s `exists_splitCurve_sq`, `exists_deuringCurve`, `exists_pow_twelve_eq_Δ`).
- **Minor (L373)**: Note $c_2\ne 0$ (since $16c_2^4=\Delta(W)\ne 0$, so $\delta_0\in F_0^\times$ is well defined) and that scaling by $(\delta_0,0,0,0)$ over $F_0$ is an $F_0$-isomorphism and therefore preserves $F_0$-rationality of $12$-torsion and $j(W)\in\cO_{F_0}$.
- **Exact fix**: Add that one-clause remark at L373.

### `P5.S1.R12` — Verdict: `major`
- **Statement**: `DEVIATION`. Checked against `GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family` (`ExistsEllipticCurvePolarisedLatticeFamilyStatement.lean:10-12`, `STATEMENT-READ`), `IsPolFibre` (`LogHermFormOfUnitDiscriminant.lean:21-23`), `IsVecOver` (`24-27`), `Out.PolAV` (`NonzeroLocus.lean:59-74`), `IsLieBasis` & `HolUnif` (`IsLieBasis.lean:15-107`), `ThetaUnifAV` (`ThetaUnifAV.lean:29-41`), `Out.Laws` (`GlobalSectionsRankAlgClosed.lean:187-212`), `Out.Laws2` (`SecBaseChangeAnySt.lean:73-78`) — all `READ (body)`. Misplaced JSONL root `exists_fullLevel_model_ample_frames` was properly excluded.
  - **Typo 1 (L408, `(i)`)**: `v \circ \operatorname{Spec}(\rho'[T])` should be `v \circ \operatorname{Spec}(\rho'[T]/(T^2))` (`epsR R = Spec(DualNumber R)` and `Chart.dualMapR` is the induced map on dual numbers).
  - **Typo 2 (L415, `(iii)`)**: `\im H : \Lambda'\times\Lambda'\xrightarrow{\sim}\Z` misuses `\xrightarrow{\sim}` on a bilinear form; replace with `\im H : \Lambda'\times\Lambda'\to\Z` is a unimodular symplectic alternating form (inducing `\Lambda'\xrightarrow{\sim}\Hom_\Z(\Lambda',\Z)`).
- **Proof**:
  - **Major (L429)**: Writes `"the composition $\Phi_s^{-1}\circ\mathrm{ex}:\C\to\C$ is a $\C$-linear automorphism sending~$1$ to $w'$ (as $d(\Phi_s^{-1}\circ\mathrm{ex})_0(1)=w'$), hence is $z\mapsto w'z$ with $w'\ne 0$ and $\Lambda'=w'L_s$"`. This is inverted! From $d(\mathrm{ex})_0(w') = v_s = d(\Phi_s)_0(1)$ and $v_s\ne 0$, one gets $d(\Phi_s^{-1}\circ\mathrm{ex})_0(w') = 1$, i.e. $d(\mathrm{ex}^{-1}\circ\Phi_s)_0(1) = w'$; lifting $\mathrm{ex}^{-1}\circ\Phi_s:\C/L_s\xrightarrow{\sim}\C/\Lambda'$ to $\C\to\C$ gives $z\mapsto w'z$ mapping $L_s$ onto $\Lambda'$, whence $w'\ne 0$ and $\Lambda'=w'L_s$. (If $\Phi_s^{-1}\circ\mathrm{ex}$ were $z\mapsto w'z$, it would map $\Lambda'$ to $L_s$, giving $\Lambda'=(w')^{-1}L_s$.)
  - **Minor (L427)**: Note $Z_0 = X_0^3 + O(X_0^4)$ near $0_E$ (so $dZ_0|_{0_E}=0$ and $X_0/Z_0 = X_0^{-2} + O(X_0^{-1})$), making $\omega_W = d(X_0/Z_0)/(2Z_0^{-1} + a_1 X_0 Z_0^{-1} + a_3) = (-1 + O(X_0))\,dX_0$ and $\omega_W|_{0_E} = -dX_0|_{0_E}$ transparent.
- **Exact fix**: Fix both statement typos (L408, L415), reverse $\Phi_s^{-1}\circ\mathrm{ex}$ to $\mathrm{ex}^{-1}\circ\Phi_s$ at L429, and add the $Z_0=X_0^3+O(X_0^4)$ verification at L427.

### `P5.S1.R13` — Verdict: `major`
- **Statement**: `EXACT`. `GlobalTheory.CommonField.exists_field` (`ExistsNumberFieldDefiningCmCurveHoms.lean:83-123`, `PROOF-READ`), `DefinedOver` (`67-70`, `READ (body)`), `PeriodMean.integral_and_conj` (`MeanLogPeriodConjugatesEqChowlaSelberg.lean:23-45`, `PROOF-READ`), plus `T.isIntegral_derivative_curve_hom_good_reduction` & `T.semiAbelian_hom_extension_dvr` (`STATEMENT-READ`).
- **Proof**:
  - **Major (L450)**: Spreads $\phi_\C$ to a finitely generated $\Bbbk$-subalgebra $R_0\subset\C$ and writes `"specialising $R_0\to\overline{\Bbbk}\subset\C$ produces a finite extension $K_\beta\subset\C$ of~$\Bbbk$ and a homomorphism $\phi_{K_\beta}:P_{1,K_\beta}\to P_{2,K_\beta}$ whose base change to~$\C$ coincides with $\phi_\C$ on the tangent space at~$0$"`. An arbitrary $\Bbbk$-algebra homomorphism $\sigma:R_0\to\overline{\Bbbk}\subset\C$ does NOT necessarily fix $\beta\in R_0$ (for example, if $\beta\in\overline{\Bbbk}\setminus\Bbbk$, $\sigma$ may map $\beta$ to another Galois conjugate). Following `SpecialisationNumberFieldAndCountableValues.lean:145-183` (`specialisation_numberField_and_countable_values`, `PROOF-READ`): first, adjoin $\beta$ and coefficients of $(d\phi_\C)_0$ to $R_0$ so $\beta\in R_0$ and $(d\phi_{R_0})_0(v_{1,R_0}) = \beta\,v_{2,R_0}$; for every $\Bbbk$-algebra homomorphism $\sigma:R_0\to\C$, base change along $\sigma$ gives a homomorphism in the countable set $\Hom(P_{1,\C},P_{2,\C})$ (rigidity, `res:A.9.7`), so $\sigma(\beta)$ belongs to the countable set $S_\C$ of Lie scalars of $\Hom(P_{1,\C},P_{2,\C})$. Since $\C$ is uncountable while $S_\C\cup\Qbar$ is countable, $\beta$ cannot be transcendental over $\Bbbk$ (otherwise any $\Qbar$-transcendental $z\in\C$ would extend $\Bbbk(\beta)\xrightarrow{\sim}\Bbbk(z)$ to a $\Bbbk$-homomorphism $R_0\to\C$ sending $\beta\mapsto z\in S_\C$). Thus $\beta$ is algebraic over $\Bbbk$; adjoining $\beta$ to $\Bbbk$ gives a finite extension $\Bbbk(\beta)\subset\C$, and then specialising $R_0$ over $\Bbbk(\beta)$ via a maximal ideal (`\overline{\Bbbk}`-lift fixing $\Bbbk(\beta)$ pointwise via Hilbert's Nullstellensatz) guarantees $\sigma(\beta)=\beta$ and yields $K_\beta\subset\C$ finite over $\Bbbk$ with $(d\phi_{K_\beta})_0(v_{1,K_\beta})=\beta\,v_{2,K_\beta}$.
- **Exact fix**: Replace the defective specialisation sentence at L450 with the two-step algebraicity-from-countability + $\Bbbk(\beta)$-specialisation argument above.

### `P5.S1.R14` — Verdict: `correct`
- **Statement & Proof**: `EXACT`, `correct`. Checked against `GlobalTheory.sum_log_norm_embedding_eq_finrank_mul_log_absNorm` (`SumLogNormEmbeddingEqFinrankMulLogAbsNorm.lean:75-91`, `PROOF-READ`) and `PeriodMean.sum_log_norm_unit` (`MeanLogPeriodConjugatesEqChowlaSelberg.lean:126-138`, `PROOF-READ`). Argument matches completely.

### `P5.S1.R15` — Verdict: `minor`
- **Statement**: `EXACT`. `GlobalTheory.mean_log_covolume_eq_mean_classGroup` (`MeanLogCovolumeEqMeanClassGroup.lean:211-313`, `PROOF-READ`) and `latticeNormDisc_conjPeriods` (`67-76`, `PROOF-READ`).
- **Minor (L483)**: `for every ideal class $C\in\mathrm{Cl}(\cO_\Kd)$ (of order $h=\#\mathrm{Cl}(\cO_\Kd)$)` reads as though each class $C$ has order $h$ as an element of the group. Change to `(where $h=\#\mathrm{Cl}(\cO_\Kd)$)`.
- **Exact fix**: Fix L483 wording.

### `P5.S1.R16` — Verdict: `minor`
- **Statement**: `EXACT`. `GlobalTheory.PeriodMean.mean_log_area` (`MeanLogPeriodConjugatesEqChowlaSelberg.lean:141-196`, `PROOF-READ`), `mean_log_period` (`202-250`, `PROOF-READ`), `exists_family` (`48-118`, `PROOF-READ`), `log_pi_sub_mean_log_latticeNormDisc` (`LogPiSubMeanLogLatticeNormDisc.lean:55-90`, `PROOF-READ`), `sum_embeddings_restrict` (`QCoreGlobPf.lean:13-30`, `PROOF-READ`). Drops unused `admG1 D` in `(b)`. `\LeanRef{GlobalTheory.IsIdealClassPoint.exists_lattice_eq}` (`LogPiSubMeanLogLatticeNormDisc.lean:10-54`) is verified `PROOF-READ` and routine.
- **Minors**:
  1. **(L568–574, Step 1)**: Explicitly state `"identifying $\Kd$ with $\sigma(\Kd)\subseteq\Bbbk\subseteq N$ via $\sigma$"` before listing (1)–(4) (currently explained only inside item (1)).
  2. **(L580, Step 2)**: Explicitly note $\Delta(\Lambda^\rho)=\rho(1)=1$ and $\Delta(L_{0,s})=s(\Delta_I)\ne 0$ (since $\Delta_I\in\cO_N^\times$) so applying `R08`~(iii)–(iv) has all non-vanishing hypotheses verified cleanly.
  3. **(L621, Step 4)**: Note that $\mathfrak{c}$ is invertible because $\cO_\Kd$ is a Dedekind domain and $\mathfrak{c}\ne(0)$.
- **Exact fix**: Add those three small clarifications in Steps 1, 2, and 4.
