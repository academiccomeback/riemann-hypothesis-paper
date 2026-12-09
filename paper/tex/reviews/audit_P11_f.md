# Statement audit, batch P11_f

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P11_S5_d.tex` (13 numbered results), `E:/Riemann Hypothesis/paper/tex/sections/P11_S5_e.tex` (3 numbered results). Total: **16** numbered results (`\label{res:<id>}` on definitions, lemmas, propositions, corollaries, and theorems; unnumbered-content remarks carrying a `res:` label — `res:P11.S5.R10.DefRem`, `res:P11.S5.R10.Rem`, `res:P11.S5.R10b.Scope`, `res:P11.S5.R10b.Ledger`, `res:P11.S5.R10c.rem`, `res:P11.S5.R10c.Scope`, `res:P11.S5.R10a.rem`, `res:P11.S5.R11.D1.rem`, `res:P11.S5.R11.rem`, `res:P11.S5.R12.rem` — are excluded from the numbered count).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), inspected via `rhq.py sig/src` and direct Lean file reads.

Totals: **16** results audited — **12 EXACT** (4 printed in stronger or unbundled form covered by the proof / another root in `\Lean`), **4 DEVIATION**, **0 WRONG**.
Statements corrected: **4** (plus matching terminology/notation fixes in `res:P11.S5.R10b.Scope`~(i) and step~4~(2) of the proof of `P11.S5.R11`).
Proofs needing repair: **0** (`[]`).

Recompilation results (`build_section.py`):
- `P11_S5_d_audit` (`E:\Riemann Hypothesis\paper\tex\build\P11_S5_d_audit\main.pdf`): `OK`, `pages=18`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 8pt)`, `undefined references (expected for other sections): 102`.
- `P11_S5_e_audit` (`E:\Riemann Hypothesis\paper\tex\build\P11_S5_e_audit\main.pdf`): `OK`, `pages=9`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`, `undefined references (expected for other sections): 98`.

Backups of originals as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P11_f/P11_S5_d.tex.orig`, `P11_S5_e.tex.orig`.

---

## 1. Summary Table

### `P11_S5_d.tex`

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P11.S5.R10.Def` | `Formalism.MainNotions.TwistedPlaces.Tab` (+ `AdmT`, `admitted`, `lamB`, `lamG`, `lenB`, `rowBr`, `eP`, `jA`, `bandI`, `flatB`, `bbB`, `Large`) | DEVIATION | Fault (a): (1) `\mathrm{rB}(\ell)`, `\mathrm{len}^\ast_C(\ell)`, `\mathrm{Lc}_B(\ell)`, `\mathrm{Lc}_G(\ell)` were introduced under `\ell \ge 1` without restricting to primes or stating Lean's totality conventions (division by `0` at `\ell=1` in `\mathrm{rB}(1)`, `\log_0 = \log_1 = 0`, `\operatorname{ord}_H(1)` / split predicates, and `\ell \mid Q_S` matching `D.host.small = QS.primeFactors` only for primes); (2) `(T11)` was under `\lambda \mid \ell_i` from line~38, whereas `BandPlaceWeightApproximation` quantifies over all finite places `\lambda` of `E`. | Restricted `\mathrm{rB}`, `\mathrm{len}^\ast_C`, `\mathrm{Lc}_B`, `\mathrm{Lc}_G` to primes `\ell` (noting the total `\N`-extension via Lean's conventions `y/0=0`, `\log_0=\log_1=0`, `\inf\emptyset=0` and prime divisors of `Q_S`); in `(T11)`, added explicit `For every finite place \lambda of E`. |
| `P11.S5.R10.L1` | `Formalism.MainNotions.TwistedPlaces.loc_le_lamB` | EXACT | Matches `loc_le_lamB`, `flatCD_le`, `lamB_nonneg` (`adm4` is `ArchimedeanSignatureMatching`, `adm6.1` gives `s + \ell^{-2} \le \nu + 2\ell^{-2}`). | none |
| `P11.S5.R10.L2` | `Formalism.MainNotions.TwistedPlaces.etaAt_le` (+ `etaAt_le_g`) | EXACT | `(a)` matches `etaAt_le` (`etaAt_le` takes `l : ℕ`; restricting to prime `\ell` omits only the vacuous composite case where `twAt L \ell = \emptyset`, `etaAt = 0`); `(b)` matches `etaAt_le_g`. | none |
| `P11.S5.R10.L3` | `Formalism.MainNotions.TwistedPlaces.etaSum_le` | EXACT | Matches `etaSum_le` and `etaSum_eq_sum` (`Summable (vvTerm D) ↔ \Sigma_{VV} < \infty`, `UpperTheory.KStar.nuBudget D = \log(Q_S t r)`). | none |
| `P11.S5.R10.L4` | `Formalism.MainNotions.TwistedPlaces.ranks_le_U` (+ `big_le_b`, `lA_lt_lStar`, `R0_add_one_le_two_pow_div_Lw`, etc.) | EXACT | All inequalities `(s1)`–`(s6)` match the Lean lemmas in `ExportBoundOfAdmissible.lean` and `NEqRZeroMulXPow.lean`. | none |
| `P11.S5.R10.L5` | `Formalism.MainNotions.TwistedPlaces.rowd_sum` | EXACT | Matches `rowd_sum` (`2 \le \ell \land \mathrm{Odd}\,\ell \iff \ell \ge 3\text{ odd}` for integers). | none |
| `P11.S5.R10.L6` | `Formalism.MainNotions.TwistedPlaces.band_w''` (+ `band_pt`) | EXACT | Matches `band_w''` (with `r_mul_eta_le`, `w''_le_b'`, `b'_le`) and `band_pt`. | none |
| `P11.S5.R10.L7` | `Formalism.MainNotions.TwistedPlaces.sum_small` | EXACT | Matches `sum_small` directly (`X = f m b L_x^2`). | none |
| `P11.S5.R10.L8` | `Formalism.MainNotions.TwistedPlaces.point_bound` | EXACT (stronger) | Lean `point_bound` takes `AdmT`, but unpacks only `(T12)` (`hRe`), `(T13)` (`hExc`), and `(T17)` (`hPar`); printed `L8` drops the unused hypotheses `(T1)`–`(T11)` and `(T14)`–`(T16)`, matching the Lean proof. | none |
| `P11.S5.R10` | `Formalism.MainNotions.TwistedPlaces.stmtF_holds` (+ `stmtU_holds`, `export_bound_of_admissible`) | EXACT | `(a)` matches `export_bound_of_admissible` (`C > 0` from `P.CLw_pos` + `(T17)`); `(b)` matches `stmtU_holds` / `stmtF_holds` (explicit `C' = 2000(\|C\|+1)^3` independent of the family; `\eps > 0` proved from `I(0) \ne \emptyset`). | none |
| `P11.S5.R10b` | `GlobalTheory.T.theta_conditions_of_inputs_of_jumpsCard` | DEVIATION | Fault (d): `R10b` printed `\GL_n` for the rank of `AutomorphicFormsFiniteGL`, colliding with C.1 fixed letter `n = \|A\|`; referenced remark `R10b.Scope`~(i) also used C.1 fixed `a = xb` for `\GL_a`. (`17` classical/theta inputs, `RecTExists`, `LinkedInputs`, `JumpsCard`, and `PointConditions'` all match.) | Renamed `\GL_n` -> `\GL_{\mathsf n}` in `R10b`, and `a` -> `\mathsf n` in `R10b.Scope`~(i). |
| `P11.S5.R10c` | `GlobalTheory.T.galoisRep_descends_at_real_places` | EXACT (stronger) | First root takes 12-field `GeometricGaloisRepCompatibility`, whereas the printed theorem assumes only the 5 inputs of `liftInj_and_nonVan_typeNZ_of_given` (3rd Lean root) needed for `P6.S4.R05`~(ii); documented in `res:P11.S5.R10c.rem`. (`TypeNZ` lift index `j \in \{1,\dots,m\}` corresponds to `Fin m`.) | none |
| `P11.S5.R10a` | `GlobalTheory.T.exists_const_tieChi_bound_of_facts` (= `GlobalTheory.ExtraFromFacts.main_alt_alt`) | EXACT (stronger) | Lean existentially quantifies `C, CT` with `0 ≤ C`; printed theorem states the explicit `C = 8 C_T` witness constructed in `ExtraFromFacts.main_alt_alt`. Hypotheses (`Hypotheses₂`, `NormChoiceFacts`, `tieChi`, `∃ Q, admDZ Q ∧ EigSpan Q`, `TieInePoly`, `SerLoc`) and conclusions (`ExtraAlt`) match. | none |

### `P11_S5_e.tex`

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P11.S5.R11.D1` | `UpperTheory.GalC.GaloisPreconditions` (+ `Tie4`) | DEVIATION | Faults (a), (b), (d): (1) `(GP1)` rank condition wrote `"every lift j"` instead of `1 \le j \le m`; (2) `(GP3)` (`provisionFirst`) misdescribed `Conclusion42` as `"the multiplicity identity of the good eigensystems"`, whereas `Conclusion42` is the scalar theta identity `\theta'\theta'^* = \lambda > 0` on non-zero isotypic pieces plus theta-lift/base-change/cuspidality properties; (3) `(GP5)` omitted `continuous` (`IsOpen rb.ker`) and `not above \ell_i and outside S_i \cup Q_i` (`SplitOut`) and quantified vaguely `"at the places above g_h"`; (4) `(GP7)` (`WeightParam`) wrote `"p running over the Harish-Chandra parameter at \tau"` instead of the multiset `P(i,\tau)` of `P11.S5.R03`; (5) `(b)` (`TieInePoly`) reused C.1 fixed letter `r` for the representation `\varrho` and omitted reference to `E_w` and the period datum (`\cref{res:P11.S2.R01a}`). | Restricted `(GP1)` to `1 \le j \le m`; corrected `(GP3)` to the first provision, unramifiedness off `\ell_i, S_i, Q_i`, and scalar theta / theta-lift properties on non-zero isotypic pieces (and aligned `R11` proof Step~4~(2)); added `continuous`, `SplitOut` exclusions, `z \in X_i`, and `every place v above g_h` in `(GP5)`; changed `(GP7)` to `P(i,\tau)` at `\mathrm{emb}_\tau, \overline{\mathrm{emb}}_\tau`; renamed `r` -> `\varrho` and specified `K'/E_w` (`\cref{res:P11.S2.R01a}`) in `(b)`. |
| `P11.S5.R11` | `UpperTheory.GalC.final_alt_alt` | EXACT (stronger) | First root proves the bundled Part~XIV `LinkedAt` theorem; printed theorem proves `(a)` `linkN_of_twGood_galoisPreconditions` (with `CutGivesAlt` discharged by `P11.S5.R07b`~(ii)) and `(b)` `Closed.of_class`, matching `rem:P11.S5.R11.rem` and `linkN_of_gd` (taking `x_0 > \xF`). | Updated `"multiplicity identity"` -> `"scalar theta identity"` in Step~4~(2) of proof for consistency with `R11.D1`~(GP3). |
| `P11.S5.R12` | `UpperTheory.Top.divinN_of_hypV` | DEVIATION | Fault (a) in `(b)`: printed `(b)` quantified over `"every lift j"` without `1 \le j \le m`, whereas `divinN_of_hypV`, `SmallLevelRankEq`, `divinN_at`, `sum_le_etaSum_num`, and `inEta_num` hold only for `j \in \mathrm{lifts}(D) = [1, m]` (`etaJ` is arbitrary outside `[1,m]`). Part `(a)` is EXACT (stronger: explicit `C' = \|C\| + 1` and `0 < \eps`). | Restricted `(b)` to `"every lift 1 \le j \le m"`. (Printed proof works verbatim.) |

---

## 2. Lean Evidence for Every DEVIATION

### `P11.S5.R10.Def` (`DEVIATION`, fault (a))

- **Domain & totality conventions (`MemPrimesOverOfMem.lean:238-264, 326-359, 528-555`, `TwistedPlaces.lean:22-64, 191-194`, `ConjEMemHostFIff.lean:56`):**
  - `D.host.small` is `H.QS.primeFactors` (`ConjEMemHostFIff.lean:56`), so `l ∈ D.host.small` holds only when `l` is a **prime** dividing `QS` (false for `l = 1` or composite `l ∣ QS`, unlike mathematical `\ell \mid Q_S`).
  - `rowBr L l` (`MemPrimesOverOfMem.lean:244-245`) divides `hB L` by `((l : ℝ) - 1) ^ (jA L l + 1)` where `jA L l = max 1 ⌈Real.logb ((l : ℝ) - 1) (lA L)⌉₊` (`TwistedPlaces.lean:39`), and `lamB_nonneg` / `rowBr_nonneg` (`MemPrimesOverOfMem.lean:349, 531`) assume `2 ≤ l`. At `l = 1`, `((1:ℝ)-1)^... = 0` relies on Lean `y / 0 = 0`, `Real.logb 0 _ = 0`, and `eP L C 1` uses `Real.logb 1 _ = 0`; likewise `ordH D l` (`TwistedPlaces.lean:43-44`) uses `sInf` with `sInf ∅ = 0`.
  - In Lean, `lamB` and `lamG` are evaluated in `loc_le_lamB`, `etaSum_le`, and `point_bound` (`MemPrimesOverOfMem.lean:384, 568`, `ExportBoundOfAdmissible.lean:893`) only at **primes** `\ell` (whereas `bandI`/`flatB` in `band_w''`/`band_pt` are used for general integers `\ell \ge 2`).
- **`(T11)` place quantifier (`TwistedPlaces.lean:191-194`):**
  ```lean
  def BandPlaceWeightApproximation : Prop :=
    ∀ i lam, TwLoc D i → tb.band i lam → ∀ l, lam ∈ placesOver D.host.E l → l.Prime →
      ∃ s : ℝ, L.sc.w'' D.R.n ≤ s ∧ s ≤ wB L ∧
        |(l : ℝ) * s - L.sc.b| ≤ C * (l * eta₃ L + l * L.Sc + L.sc.b / l + s + l * large₂ L)
  ```
  The quantifier `∀ i lam` ranges over **all** finite places `lam` of `E`, not just places above `D.nd.l i` (which line~38 of `P11_S5_d.tex` otherwise binds `\lambda` to).
- **Change & proof check:** Restricted `\mathrm{rB}`, `\mathrm{len}^\ast_C`, `\mathrm{Lc}_B`, `\mathrm{Lc}_G` to primes `\ell` (with a parenthetical recording the total `\N`-extension via Lean's conventions `y/0=0`, `\log_0=\log_1=0`, `\inf\emptyset=0` and prime divisors of `Q_S`), and added `For every finite place \lambda of E` inside `(T11)`. `L1` proof (lines~78–86) works at prime `\ell = \ell_i \ge 2`; no proof repair needed.

### `P11.S5.R10b` (`DEVIATION`, fault (d))

- **Blueprint C.1 Principle 1 (`paper/blueprint/blueprint.md:241`):**
  `x, \varepsilon, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j` have fixed meaning and are never reused; rank of a general unitary/linear group is written `\mathsf n`.
- **Lean source (`ExistsSpanFormsNeBot.lean:23-29`, `WeightsConj.lean:50-58`):**
  `GlobalTheory.Published.AutomorphicFormsFiniteGL` and `UpperTheory.GalS.CuspUAlt` / `CarUAlt` quantify over an arbitrary rank `a : ℕ` (`1 \le a`, `2 \le a`), unrelated to C.1 fixed `n = |A|` or `a = xb`.
- **Change & proof check:** Replaced `\GL_n` with `\GL_{\mathsf n}` in `res:P11.S5.R10b` (matching `P10_S9.tex:5, 9`), and `a` with `\mathsf n` in `res:P11.S5.R10b.Scope`~(i). No proof repair needed.

### `P11.S5.R11.D1` (`DEVIATION`, faults (a), (b), (d))

- **Lean source (`GaloisPreconditions.lean:13-32`, `CuspidalGaloisUnramified.lean:19-34`, `SumRepresentations.lean:167-174`, `ResidualIrreducibleRankR.lean:109-114`, `DataN.lean:504-506, 1324-1331`, `JumpDictionary.lean:17-38, 113-116`, `CentralIdemCoeff.lean:66-84`, `RhoBar.lean:36-38`):**
  1. **`(GP1)` (`GaloisPreconditions.what₂` -> `TwistedPlaces.adm3`, `TwistedPlaces.lean:142`):** `∀ j ∈ SizeData₂.lifts D, ∀ w, TwPl D w → zeroSpaceRankAtPlace j w = dZ0 j`, where `lifts D = Finset.Icc 1 D.R.m`. Printed text omitted `1 \le j \le m`.
  2. **`(GP3)` (`GaloisPreconditions.Conclusion1 : provisionFirst D`):**
     ```lean
     def provisionFirst (D : D7) : Prop :=
       provisionFortyOne D ∧ CuspidalGaloisUnramified' D ∧ Conclusion42 D
     ```
     Here `CuspidalGaloisUnramified'` is identically `True` (`TrivialLocalCondition.lean:89`), `provisionFortyOne` (`CuspidalGaloisUnramified.lean:19-27`) comprises `IsHeckeGaloisQ`/`∃ r, GoodR`, component compatibility for `ptV P = ptV P'`, and `G1, G2a, G3, G4` (unramified outside `l i, S i, Q i`), and `Conclusion42` (`SumRepresentations.lean:167-174`) states that for every non-zero isotypic piece `what₂.isot (N.j i) σ ≠ ⊥`, `\theta'_{\mu_i,j_i}(\theta'_{\mu_i,j_i})^*` acts as a positive real scalar `\lambda > 0` (`(B)` of `P11.S1.R12`) together with `thetaOf`, `HasParamW`/`IsBCV`, and `IsCuspIso` when `N.goodRow σ`. It is **not** `"the multiplicity identity of the good eigensystems"` (the multiplicity sum belongs to `ConclusionZ` in `(GP4)`).
  3. **`(GP5)` (`GaloisPreconditions.rhoBar : ResidualIrreducibleRankR D`):**
     `IsRhoBar` (`DataN.lean:1324-1331`) requires `IsOpen (rb.ker : Set (G H.E N.Om))` (continuity of `\bar\rho`) and quantifies `∀ x w, SplitOut N i w → ...` where `SplitOut N i w` (`DataN.lean:504-506`) is `IsSplitPl H w ∧ w ∉ placesOver H.E (N.l i) ∧ w ∉ N.S i ∧ w ∉ N.Q i`, while `ResidualIrreducibleRankR` checks `¬ charpoly(rb(gam0 i v)).IsRoot (residue (chi1 i (gam0 i v)))` at every `v ∈ placesOver H.E (H.g k)`. Printed `(GP5)` dropped `continuous`, dropped `not above \ell_i and outside S_i \cup Q_i` (`SplitOut`), and omitted `z \in X_i` / `every place v above g_h`.
  4. **`(GP7)` (`GaloisPreconditions.weight : WeightParam D`, `JumpDictionary.lean:17-38, 113-116`):**
     ```lean
     def WeightParam : Prop := ∀ i ρ,
       D.naut.infWt i (embOver D ρ false) = (PP D i ρ).map (fun p => ((p - 1 / 2 : ℚ) : ℂ)) ∧
       D.naut.infWt i (embOver D ρ true) = (PP D i ρ).map (fun p => ((-(p - 1 / 2) : ℚ) : ℂ))
     ```
     `PP D i ρ` (`JumpDictionary.lean:20-22, 38`) is the multiset `P(i,\tau)` of `\cref{res:P11.S5.R03}` (`P11_S5_a.tex:229`: `v_1,\dots,v_{k-1}, -b_1,\dots,-b_m, -e_{j_i}+\frac{t+1}{2}-1,\dots,-e_{j_i}+\frac{t+1}{2}-t`), **not** the Harish-Chandra parameter itself (`(v, b, e)`).
  5. **`(b)` (`Tie4.TieInePoly`, `CentralIdemCoeff.lean:66-84`):**
     Quantifies over `m : ℕ` and `r : GE D.nd →* GL (Fin m) (D.nd.O i)` (`Continuous`), reusing C.1 fixed letter `r` (`r = k + m - 1`) in printed prose, and uses potential crystallinity over `K' : FinExt (D.nd.l i)` containing `(D.nbr i w hw).Kw` for the local period datum `(D.loc (D.nd.l i)).PD ...` (`\cref{res:P11.S2.R01a}`).
- **Change & proof check:** Updated `(GP1)`, `(GP3)`, `(GP5)`, `(GP7)`, `(b)` (renaming `r` -> `\varrho`, avoiding C.1 letters `r, d`), and aligned `"multiplicity identity"` -> `"scalar theta identity"` in Step~4~(2) of `P11.S5.R11`'s proof. `R11.D1` is a definition and `R11`'s proof applies `GaloisPreconditions`/`Tie4` to `R07b`~(ii), `R10a`, and `R12`; no proof repair needed.

### `P11.S5.R12` (`DEVIATION` in `(b)`, fault (a))

- **Lean source (`DivinNOfHypV.lean:76-131`, `GlobalTheoremInputs.lean:52-64`, `SumLeEtaSumNum.lean:60-74`):**
  ```lean
  theorem divinN_of_hypV ... : DIVinN Fm := by ... refine ⟨|C| + 1, ..., fun x hx i j hj => ?_⟩
  def DIVinN Fm := ∃ C x0, ∀ x ≥ x0, ∀ i, ∀ j ∈ SizeData₂.lifts (Fm.D x i), DIVinN_at (Fm.L x i) j C
  ```
  Here `SizeData₂.lifts D = Finset.Icc 1 D.R.m`, and `SmallLevelRankEq` (`GlobalTheoremInputs.lean:52-54`) only asserts `dZ0 j = D0` for `j ∈ lifts D`; `DataRows.etaJ : ℕ → Pl → ℚ` (`DataRows.lean:162`) is arbitrary outside `1 \le j \le m`, and `inEta_num` (`SumLeEtaSumNum.lean:60-74`) likewise uses `(i : ℕ) + 1 ∈ lifts D` for `i : Fin m`. Part `(b)` of `P11.S5.R12` omitted `1 \le j \le m`.
- **Change & proof check:** Changed `"and every lift $j$:"` to `"and every lift $1\le j\le m$:"`. The printed proof of `(b)` (`"apply (a)"`) holds verbatim for `1 \le j \le m`; no proof repair needed.

---

## 3. Notes on `EXACT (stronger)` and Partially Unfolded Items

- **`P11.S5.R10.L8`**: drops unused `(T1)`–`(T11)`, `(T14)`–`(T16)` from `AdmT`; proof matches Lean's `point_bound`.
- **`P11.S5.R10b.Scope`**: `(i)`–`(iii)` summarize one level of `ThetaLocalInputsAlt` (with `CuspUAlt`, `CarUAlt` unfolded to one level), `LinkedInputs`, and `PointConditions'`, as documented by its existing `res:P11.S5.R10b.Scope` notice.
- **`P11.S5.R10c`**: assumes the minimal 5 classical/automorphic hypotheses of 3rd Lean root `liftInj_and_nonVan_typeNZ_of_given` rather than the 12-field `GeometricGaloisRepCompatibility` of the 1st root `galoisRep_descends_at_real_places`; documented in `res:P11.S5.R10c.rem`.
- **`P11.S5.R10a`**: exhibits explicit `C = 8 C_T` from the proof of `GlobalTheory.ExtraFromFacts.main_alt_alt`.
- **`P11.S5.R11.D1.rem`**: explicitly documents that inner predicates of `(GP2)`, `(GP6)`, `(GP11)`, `(GP14)`, `(GP18)`, `(T2)` remain at one level of unfolding, and that `P11.S5.R11` uses `GaloisPreconditions` and `Tie4` abstractly via `P11.S5.R07b`~(ii) and `(GP1)`–`(GP4)`, `(GP13)`.
- **`P11.S5.R11`**: states the family theorem `linkN_of_twGood_galoisPreconditions` + `Closed.of_class`, omitting the Part~XIV `LinkedAt` wrapper of 1st root `final_alt_alt` (documented in `res:P11.S5.R11.rem`). Notice `x \ge x_0` in `(a)` ensures `x > \xF` since Step~6 takes `x_0 = \max(x'_c, x_1^\flat, x_2, \xF+1)`.
- **`P11.S5.R12 (a)`**: witnesses explicit `C' = \|C\| + 1` from `divinN_of_hypV` and notes `\eps > 0` explicitly (`heps : 0 < eps`).
