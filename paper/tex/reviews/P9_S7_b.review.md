# Referee Report: `P9_S7_b` (`P9.S7.R07` and `P9.S7.R08`)

Reviewer audit of [P9_S7_b.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S7_b.tex) and [P9_S7_b.evidence.md](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S7_b.evidence.md) against the Lean 4 formalization at `E:/Riemann Hypothesis/lean-archive/lean/src`.

Baseline build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S7_b.tex" --name P9_S7_b_ref`):
`OK  P9_S7_b_ref  pages=8  undef_refs=22  undef_cs=0  mult_labels=0  overfull(>10pt)=1 (max 18pt)` (specifically `Overfull \hbox (17.89467pt too wide)` at line 157).

## STATEMENT AUDIT

| Unit ID | First Lean root | Verdict | What differed |
|---|---|---|---|
| `P9.S7.R07` | `RootFieldNumerics.antisymmetry_tower_theorem` | `DEVIATION` | (a) Lean totality (`Real.log 0 = 0`, `x / 0 = 0`) carried silently in hypothesis `(ii)` (`B_1 \in \N`, `B \ge B_1` permits `B = 0`, where `\frac{\log B}{B}` is undefined in ordinary mathematics) and in the conclusion (`B_1' \in \N` permits `B = 0, 1`, whereas Lean sets `max B₁ 2`); (b) hypothesis `(i)` is titled "\emph{Proportionality} (\cref{res:P9.S6.R12})" while stating only `\vol(c) > 0`, whereas `T.Proportional` in Lean (`Proportional.lean:67-69`) and `\cref{res:P9.S6.R12}` has three clauses (the Lean proof extracts only `hvol`, so keeping `\vol(c) > 0` is a valid strengthening, but mislabelling it as full Proportionality conflicts with `P9.S6.R01`/`P9.S6.R12`); similarly `(iv)` prints only `h9.1` of `I9` (`Proportional.lean:133-137`), matching what the proof uses. |
| `P9.S7.R08` | `GlobalTheory.CompanionTheory.Ar.Top.propA_of_goodOrigin` | `WRONG` | (a) Internal letter clash inside one statement: line 85 defines `$c$` as coefficient data (`F_c`), lines 87-88 call components `$a$`, and lines 94, 99 reuse `$c$` as the component summation index (`\sum_c PP_{B,c}`); (b) invented/undefined symbol `\iota_0(\sqrt{-d})` instead of the PEL host datum `H = (d, \mathrm{rt}, w_0, \bar{\cdot}, \mathrm{rt}_0)` (`Host`, `\cref{res:P9.S6.R01.D1}(a)`); (c) false base description of `X_o`: Lean takes a family `Xo : ∀ l : Level H, Moduli D l` (`IsGlobal`) where `X_o(l)` lives over `\operatorname{Spec} K_A`, not a single scheme "over the base ring of `l`"; (d) line 90 asserts undefined "ambient convergence, moduli-twist, and Hodge-tie comparison packages of `\cref{res:P9.S6.R06}` and `\cref{res:P9.S6.R01}`", neither of which defines `TwistAut` or `CmpPair`, instead of the foundational Part IX §§1–2, §6 and Appendix A.9 inputs (`AgreementPos`, `Given.hIn`, `CmpPair`, `TwistAut`); (e) undefined `m_a` and `\mathrm{bad}_T` in `(i)`–`(ii)` and `B \ge 2` vs Lean `GoodOrigin.Extra`'s `∀ B ∈ \N` in `(ii)`; (f) Lean totality `B_1 \in \N` in `(b)` whereas `thmBA_of_thmB_propA` produces `max B₁ 2`. |

---

## Unit 1: `P9.S7.R07` — Arithmetic intersection numbers on the tower

**Verdict (pre-repair): `minor`**

### Lean evidence checked
- `RootFieldNumerics.antisymmetry_tower_theorem` and `inWall_and_dominant_of_eq_neighbors` (`AntisymmetryTowerTheorem.lean:31-224`): **PROOF-READ**.
- `GlobalTheory.CompanionTheory.Ar.Top.thmB_functional` (`TowerTheoremB.lean:15-17`), `RootTower.ThmB`, `ThmW`, `InWall` (`HeckeSectionsIsotropicCommutatorPairingPower.lean:12-14, 48-56`), `Proportional`, `I9` (`Proportional.lean:67-69, 133-138`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.AntisymPerturbation.Statement`, `GlobalTheory.T.polarization_polynomial_coeff_bound`, `GlobalTheory.T.antisymmetric_perturbation_bound`: **PROOF-READ**.

### Findings
1. **Statement (`DEVIATION`, minor)**:
   - Hypothesis `(ii)` and conclusion allow $B = 0$ via `B_1 \in \N` and `B_1' \in \N`, silently importing Lean's `Real.log 0 / 0 = 0`.
   - Hypothesis `(i)` is titled "\emph{Proportionality}" while stating only `\vol(c) > 0` (`hvol` of `T.Proportional`), conflicting with the three-clause definition in `\cref{res:P9.S6.R01}` and `\cref{res:P9.S6.R12}`.
2. **Undefined Lean identifier in prose (lines 51, 62 — minor, Rule W1/W7)**:
   - `$x \in \mathrm{InWall}(j, \tau, \frac{1}{8(N+1)})$` uses the Lean predicate `InWall`, which is never defined in ordinary mathematical prose anywhere in Part IX (it appears only inside `\Lean{...}` of `P9_S7_a.tex`).
3. **Proof typo (line 41 — minor)**:
   - `Since $1 \le j < N$, we have $j-1 < j \le j$` is garbled (`j \le j` instead of explaining that $0 \le j-1 < j$ and $j \ge j$ make the indicator $0$ at $j-1$ and $1$ at $j$).
4. **Symbol clashes inside the proof (minor, C.1)**:
   - `x_0(\tau)`, `x \in K_\tau`, `P_\Phi(x)` (lines 35–66) clash with the polynomial indeterminates $x_{\tau,i}$ (and the C.1 reserved letter $x$).
   - `\Phi` is used both for a linear functional (lines 27–33) and for the remainder functional (lines 73–78), clashing with `\Pl = \Phi` and the moduli automorphism $\Phi$ in `R08`.
   - Line 53 and 66 use `\epsilon` instead of `\eta` (which `P9_S5.tex` uses in `\cref{res:P9.S5.R03}`).
   - Line 68 uses $a_\tau, b_\tau$ (clashing with $a, b$ in hypothesis `(iii)`).
   - Line 72 defines the scalar $c = d_{Fl}! \prod_\tau \prod_{i<k} (k-i)^{-1}$ on the very same lines (72–74) where $c$ denotes a component of $T$ (`PP_{B,c}`, `\vol(c)`, `\sum_c`).
5. **Computations & signs verified exact**:
   - $\delta = \frac{1}{4(N+1)}$ gives $\abs{x_{s,i}} \le N\delta + \frac{\delta}{4} = \frac{4N+1}{16(N+1)} \le \frac{1}{2}$ and off-wall gaps $\ge \delta - \frac{\delta}{4} - \frac{\delta}{4} = \frac{\delta}{2} = \frac{1}{8(N+1)}$.
   - Polarisation multinomial bound $\binom{d}{\mathfrak m} \ge 1$, Weyl denominator sign, and $P_{\mathcal E}(x) = P(x) - \vol_T h(x) - \Delta(x) l(x)$ with $\alpha_\tau = \tilde\alpha_\tau / (\vol_T (d_{Fl}+1) c_\Delta)$ and $\beta_\tau = \tilde\beta_\tau / (\vol_T (d_{Fl}+1) c_\Delta)$ are exact (noting two minuses in $-\vol_T(-\sum (\alpha_\tau-\beta_\tau)\mathrm{Sh}_{j,\tau}(L(x)^{d_{Fl}+1}))$ combine with the minus in $\mathrm{Sh}_{j,\tau}(L(x)^{d_{Fl}+1})$ to yield $-\Delta(x) l(x)$).

### Exact fixes for `P9.S7.R07`
- Rename `(i)` to `\emph{Positive component volumes} (from proportionality, \cref{res:P9.S6.R12})`; in `(ii)`, require `for every integer $B \ge B_1$ with $B \ge 2$`; in the conclusion, write `and an integer $B_1' \ge 2$`.
- In the proof: rename the linear functionals $\Phi \to \mathcal L$ (line 27) and $\Phi \to \mathcal E$ (line 73); rename weight points $x_0(\tau) \to w_0(\tau)$ and $x \in K_\tau \to \mu \in K_\tau$; clarify $0 \le j-1 < j$ on line 41; replace `\mathrm{InWall}(j, \tau, \frac{1}{8(N+1)})` on lines 51 and 62 with explicit prose referencing the wall conditions of `(ii)`; replace `\epsilon` with `\eta` (`\cref{res:P9.S5.R03}`); rename $a_\tau, b_\tau \to \tilde\alpha_\tau, \tilde\beta_\tau$ and scalar $c \to c_\Delta$ on lines 68–72.

---

## Unit 2: `P9.S7.R08` — Galois averaging

**Verdict (pre-repair): `major`**

### Lean evidence checked
- `GlobalTheory.CompanionTheory.Ar.Top.propA_of_goodOrigin` (`GoodTowerGlobalExtra.lean:22-29`): **PROOF-READ**.
- `TowerOriginVectorBundle` (`propA_of_origin`), `HodgeTieGalois` (`propA_of_hodgeTower`, `relabGroup`), `HodgeTiesDistinctGeneric` (`exists_perm_isImageCpt`), `TowerSymmetryLimitCompat` (`PropA_of_limits`), `TowerTheoremBAveraged` (`thmBA_of_thmB_propA`), `FlagHeightLabelInvariant` (`hhFl_labelInv`), `CmpPairOfInputs` (`PairTop.cmpPair`), `RootModelComparisonLimit` (`cmp_root`), `TwistAutHolds` (`twistAut`), `ModuliTwistAutomorphism` (`moduli_twist_phi`, `moduli_isReduced`), `ExistsUniqueHostAutEmbedding`, `PrimeDivisorsOfOmegaBundle` (`hodgeTie_of_rootOrigin`), `RootModelOriginCompatibility` (`o_algover`), `CmpHodgeTiedHolds` (`cmpHodgeTied`), `thetaUnifAV_all`, `PairIsoK.pair_iso`, `goodTower_volume_of_reduced`: **PROOF-READ**.
- Every `\Lean{...}`, `\LeanRef{...}`, and Ledger declaration checked via `sig`/`src`: **VERIFIED**.

### Findings
1. **Statement (`WRONG`, major)**:
   - *Letter clash inside statement*: `$c$` is coefficient data in line 85 (`F_c`), while lines 87–88 call components `$a$` and lines 94, 99 sum over `$c$` (`\sum_c PP_{B,c}`).
   - *Undefined symbol and wrong moduli base*: line 85 writes `\sqrt{-d} \in E`, undefined `\iota_0(\sqrt{-d})`, and `moduli scheme X_o = X_o(D,l) over the base ring of l`, whereas Lean (`Host`, `Moduli`, `IsGlobal`) has host datum $H = (d, \mathrm{rt}, w_0, \bar{\cdot}, \mathrm{rt}_0)$, family $X_o(\cdot)$ over all levels, and $X_o(l)$ over $\operatorname{Spec} K_A$.
   - *Undefined bundled packages*: line 90 assumes "the ambient convergence, moduli-twist, and Hodge-tie comparison packages of `\cref{res:P9.S6.R06}` and `\cref{res:P9.S6.R01}` hold for $(E, H, D, l, X_o, c, Y, T, o, I)$", which do not exist in those results. In Lean, `propA_of_goodOrigin` assumes `AgreementPos` (`\cref{res:P9.S6.R06}`), `TwistAut` (`TwistAut_holds`), `CmpPair` (`cmpPair_of_inputs`), and `Given` (only `PB.Inputs` is unpacked), all supplied by the foundational Part IX §§1–2, §6 and Appendix A.9 inputs (`\cref{res:P9.S1.R06}`–`\cref{res:P9.S1.R24}`, `\cref{res:P9.S2.R09,res:P9.S2.R10,res:P9.S2.R24}`, `\cref{res:P9.S6.R06}`, `\cref{res:A.9.2,res:A.9.7}`).
   - *Undefined `m_a` and `\mathrm{bad}_T`, plus totality & `B` quantifier*: `m_a` in `(i)` is the fixed datum's projective dimension `\mathsf m_c` and `\mathrm{bad}_T` in `(ii)` comes from `TowerOrigin` (`\cref{res:P9.S6.R01}`); `o.Extra` quantifies over all $B \in \N$; conclusion `(b)` has `B_1 \in \N` allowing $B < 2$ instead of $B_1 \ge 2$ (`max B₁ 2`).
2. **Proof Step 3 (line 118 — MAJOR)**:
   - Completely inverted scheme/embedding geometry and non-existent `\operatorname{Spec} \cO_l`. Line 118 states that $X_o \times_{\operatorname{Spec} \cO_l} \operatorname{Spec} F_c \to X_o$ is a topological embedding and $Y$ embeds as a dense open subscheme of it. In Lean (`HodgeTiesDistinctGeneric.lean:101-110, 200-239`, `PushInvertible.lean:49-66`), `X_o(l)` is over $\operatorname{Spec} K_A$, $Y_F := Y \times_{\operatorname{Spec} \cO_F} \operatorname{Spec} F \to Y$ is the topological embedding (`isEmbedding_fst`, from surjectivity on stalks of $\operatorname{Spec} F \to \operatorname{Spec} \cO_F$), and $j_\Q \colon X_o(l)_F := X_o(l) \times_{\operatorname{Spec} K_A} \operatorname{Spec} F \hookrightarrow Y_F$ is a dense open immersion (`Model`), giving the composite topological embedding $j \colon X_o(l)_F \to Y$. Pulling $\Phi \in \mathrm{Aut}_{K_A}(X_o(l))$ back along $X_o(l)_F \to X_o(l)$ gives an automorphism $\Phi_F$ of $X_o(l)_F$, whose action on lifts of maximal generisations of $Y$ induces $\pi_c$ and `IsImageCpt`.
3. **Proof Step 3 (lines 125–128 — MAJOR)**:
   - Omitted $s$-shift in the fundamental-line limit comparison. Line 127 writes
     `\lim_{t \downarrow 0} (e_1 I(M(B,c); \ell_{B,c,t}(w)) - e_2 I(M(B,\pi_c c); \ell_{B,\pi_c c,t}(w))) = 0`,
     comparing unshifted indices $w$ on both sides, whereas line 123 matches $L_c(s\tau, i)$ with $L_{\pi_c c}(\tau, i)$ and Lean (`CmpPairOfInputs.lean:96-141`, `RootModelComparisonLimit.lean:27-64`) compares $\ell_{B,c,t}(s \cdot u)$ on $M(B,c)$ with $\ell_{B,\pi_c c,t}(u)$ on $M(B,\pi_c c)$ (equivalently $\ell_{B,c,t}(u)$ with $\ell_{B,\pi_c c,t}(s^{-1}\cdot u)$). Only with this $s$-shift does $\mathrm{Sym}(\Psi)$-invariance of `rootOnFund` (`root_fundamental_weight_duality`) produce $x_{B,c,t}(s \cdot w)$ vs $x_{B,\pi_c c,t}(w)$ at line 131.
4. **Ledger conversion & over-attributed target (minor)**:
   - `GlobalTheory.T.moduli_twist_automorphism` (`ModuliTwistAutomorphism.lean:10-17`, `ModuliTwistAutomorphismStatement.lean:8-10`, `dom=2`) is a one-line routine consequence of representability `Xo.rep` on reduced schemes (`GlobalTheory.T.isReduced_moduli'`). It must be moved out of Ledger item (2) into Step 2 as a `\LeanRef`, keeping `twist_iso_nonempty`, `twist_inverse_iso`, and `twist_ok_all` in Ledger (2).
   - Ledger item (3) cites `goodTower_volume_of_reduced` (the top-level `R21` wrapper) rather than `cmpPair_of_inputs` / `propA_of_goodOrigin`.
5. **Other minor issues & formatting**:
   - Step 1 (line 110): add `\LeanRef{GlobalTheory.T.root_model_origin_compatibility}` (called inside `TowerOriginVectorBundle.lean:57`), and clarify that the distinct generic points covering maximal generisations of $Y$ are the generic points $\eta_{\xi_{0,B,c}}$ on $Y$ underlying $\mathfrak M_{B,c}$ (not generic points of $M(B,c)$).
   - Step 2 (line 115): replace the vague `(up to replacing g by g^{-1})` with the exact relation $s(\tau) = \tau \circ g$, $s^{-1}(\tau) = \tau \circ g^{-1}$, applying `TwistAut` to $g^{-1}$ (`HodgeTieGalois.lean:47-59`).
   - Step 3 (line 118): avoid reusing the reserved letter $r$ for $\Phi_F$ (and replace prime $r \in S_B$ by $\mathsf p \in S_B$ in `(ii)` and Steps 1, 3); define $L_c$, $\delta_{B,c}$, $x_{B,c,t}$, $\ell_{B,c,t}$ explicitly.
   - Step 4 (lines 144–158): cite `\cref{res:P9.S5.R04.L1}\textup{(a)}` for $\dim X_{Fl}(\Psi, N) = d_{Fl} + 1$ and note $[E:\Q] = 2\abs{\Psi} > 0 \implies \Psi \neq \emptyset$; avoid reusing $B_1$ (call R07's cutoff $B_0$ and set $B_1 := \max(B_0, 2)$); use $\sigma \in \Gamma$ rather than $g \in \Gamma$ to avoid clash with $g \in \mathrm{Aut}(H)$.
   - Line 157 causes `Overfull \hbox (17.89467pt too wide)`: break via `multline*`.

### Exact fixes for `P9.S7.R08`
- Rewrite the statement with host datum $H = (d, \mathrm{rt}, w_0, \bar{\cdot}, \mathrm{rt}_0)$, family $X_o(\cdot)$ ($X_o(l)$ over $\operatorname{Spec} K_A$), coefficient data $c_0$ with field $F := F_{c_0}$, component index $c$ consistently across `(i)`, `(ii)`, `(a)`, `(b)`, $\mathsf p \in S_B$ and $B \in \N$ in `(ii)` (defining $\mathsf m_c$, $X_{\mathrm{Sys}_c}$, $\mathrm{bad}_T$), explicit foundational Part IX §§1–2, §6 and Appendix A.9 inputs instead of non-existent `R06`/`R01` packages, and $B_1 \ge 2$ in `(b)`.
- Rewrite Step 1–4 and the Ledger remark in line with Findings 2–5 above, and break the line-157 display cleanly.

---

## Pre-repair tally
- Wrong/deviating statements found: **2** (`P9.S7.R07` `DEVIATION`; `P9.S7.R08` `WRONG`)
- Blockers found: **0**
- Majors found: **3** (statement of `P9.S7.R08`; inverted scheme/embedding geometry in `R08` Step 3; missing $s$-shift in `R08` Step 3 fundamental-line limit)
- Minors / Ledger / build issues: `InWall` prose identifier, line 41 typo, proof letter clashes & `\epsilon` in `R07`; `root_model_origin_compatibility` & generic-point phrasing in `R08` Step 1, `g^{-1}` precision & `moduli_twist_automorphism` Ledger conversion in Step 2, reserved letters `r, B_1, g` in Steps 3–4, missing `\cref{res:P9.S5.R04.L1}(a)`, and `18pt` overfull hbox at line 157.
