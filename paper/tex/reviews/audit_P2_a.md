# Statement audit, batch P2_a

Files audited: `sections/P2_S1_a.tex`, `sections/P2_S1_b.tex`, `sections/P2_S2_a.tex`, `sections/P2_S2_b.tex`.
Source of truth: the Lean archive (statements read with `rhq.py sig/src/file`; structures and definitions unfolded).
Scope: statements only. Proofs were read only where needed to decide what a statement means or whether a printed strengthening is what the proof gives.

Totals: 38 numbered results. EXACT 34, DEVIATION 4, WRONG 0. Statements corrected: 4 (in 2 files). No proof was invalidated; no Ledger remark was needed.
Recompiled after the edits: `P2_S1_b_audit` (13 pages) and `P2_S2_a_audit` (23 pages), both OK, 0 undefined control sequences, 0 multiply defined labels (the overfull boxes of `P2_S2_a` are the same 23 as in the earlier build; they come from the Lean lines).

"EXACT (stronger)" below means: the printed statement implies the Lean statement of the first root and the extra content is either the witness used by the Lean proof (checked in the proof body) or a consequence written out in the printed proof.

## Table

| id | first Lean root (of the `\Lean` line) | verdict | what differed | what was changed |
|---|---|---|---|---|
| P2.S1.R01 | `Formalism.HC.Frame.A0` (+ `Frame`, `n0`, `o`, `cc`, `iod`, `Psi`, `tau1`, `tau2`, `Xp`, `Xm`, `GG`, `HGrp`, `c0`) | EXACT | nothing (Lean realises $A$ on `Fin ord`; immaterial) | none |
| P2.S1.R02 | `Formalism.HC.ModData.exists_gen` | EXACT (stronger) | (i) is stated for every generator $a_0$ (Lean picks one); (Q2) quantifies over integers prime to $2M$ instead of units mod $\operatorname{lcm}$: equivalent | none |
| P2.S1.R03 | `Formalism.HC.ModData.art_surj` | EXACT (stronger) | (a5) is an iff (Lean `art_eq_one` gives one direction); (c) adds $Q_S=\operatorname{lcm}(2^{\nu+2},N_\psi)$ and quantifies over all integers $u$ (Lean: naturals) | none |
| P2.S1.R04 | `Formalism.HC.Der.zO_sub_mem_iff` | EXACT (stronger) | (d) is stated for an arbitrary subfield $E'$ of $\mathbb Q(\zeta_N)$; the Lean roots `inertia`, `frob_any`, `decomp` are for the field of a raw host (these are P2.S1.R06 (ii)) | none |
| P2.S1.R05 | `Formalism.HC.Der.art_surj` (`HostDer` fields) | EXACT | nothing | none |
| P2.S1.R06 | `Formalism.HC.Der.frob_any` | EXACT | (iii) omits the clause $g_1(\sigma)=\mathrm{psAt}(p)$ of `HostDer.frob`; it is contained in $\mathrm{gal}(\sigma)=\mathrm{art}(p)$ because `psAt p` is by definition the first coordinate of $\mathrm{art}(p)$ | none |
| P2.S1.R07 | `Formalism.HC.Der.splitK` | EXACT (stronger) | (ii) adds the equivalent form (S2) | none |
| P2.S1.R08 | `Formalism.HC.Der.diffSupport` | EXACT | nothing | none |
| P2.S1.R09 | `Formalism.HC.Der.Rd.log_rd` | EXACT | (b1) rewrites `rho` as $1-[\Gamma_\delta:\Gamma_\delta\cap U]^{-1}$ and the hypothesis of `rho_le_half` as "index $\le2$": equivalent | none |
| P2.S1.R10 | `Formalism.HC.Der.norm_mu` | EXACT | nothing | none |
| P2.S1.R11 | `Formalism.HC.AnyGrp.theta_mem` | DEVIATION | the statement listed an object "$\xi$ as there" that is defined neither in P2.S1.R02 nor in P2.S1.R03 (the map is called $\beta$ in R02); the proof uses $\xi$ | statement now defines $\xi=\mathrm{pr}_B\circ\eta$ |
| P2.S1.R11a | `UpperTheory.V.AbF` (+ 22 definitions) | EXACT | restrictions to prime $\ell$, $\varepsilon>0$, $Y>1$, $x>0$, $q,d\ge1$ are stated as conventions in the definition; item (5) only points to P2.S3.R01 (NOT CHECKED here, other batch) | none |
| P2.S1.R12 | `UpperTheory.Top.fieldChi` | EXACT (stronger) | $e_0(\psi)\ge2$ and the explicit values of $c(\psi)$, $e_0(\psi)$ are the witnesses of the Lean proof | none |
| P2.S1.R12a | `UpperTheory.V.isCMField_of_isChiField` | EXACT | nothing | none |
| P2.S2.R01 | `Formalism.ZeroFreeDirichlet.zFRDirichlet` | EXACT (stronger) | one constant $c_\star\le\frac12$ serves (a) and its corollaries; $c_0=c_\star/3$ in (b); bounds $c_g\le1$, $c_e\le\frac18$ (Lean: separate existentials) | none |
| P2.S2.R02 | `Formalism.ZeroFreeDirichlet.siegelLower` | EXACT | one constant for (a) and (b) | none |
| P2.S2.R03 | `GlobalTheory.exists_prod_abs_sub_ge_on_segment` | EXACT | nothing | none |
| P2.S2.R11 | `QH.count_bad` | EXACT | $C\ge0$ and one $C$ for (a), (b) (Lean `count_bad`: $C$ real; `count_bad_core`: $C\ge0$); the convention on $\zeta(1)$ is stated | none |
| P2.S2.R08 | `...PrimesInProgressions.Dens.log_density_bound` | EXACT | sign conditions on $A_d,B_d,C_d$, $\eta\le\frac12$ added (Lean: real constants) | none |
| P2.S2.R05 | `...PrimesInProgressions.turan_power_sum_bound` | EXACT (stronger) | printed with the witnesses $C=1600$, $A=1$ of `DHTuran2`, and $16e^2$ of `powerSum_second_main` | none |
| P2.S2.R07 | `...PrimesInProgressions.deuring_heilbronn_lossy` | DEVIATION (notation) | in (b) the letter $L$ denoted a real number in the same sentence as the $L$-function $L(\cdot,\chi_1)$ | $L$ renamed $\lambda$ in (b); one symbol synchronised in the proof |
| P2.S2.R12 | `...PrimesInProgressions.smoothed_explicit_formula` | DEVIATION | (c): "Let $M$ be an integer with $8\mid M$" (Lean: `[NeZero M]`, $M\ge1$); $e$ both the pair $e(M)$ and the base of the exponential | (c): "$M\ge1$"; exponential written $\exp(\cdot)$ |
| P2.S2.R13 | `explicitFormula_closed` | EXACT (stronger) | (a) adds the variant with $\lvert\gamma\rvert\le T$ | none |
| P2.S2.R14 | `QH.psi_thin` | EXACT | nothing | none |
| P2.S2.R15 | `...PrimesInProgressions.pnt_progressions_relative_weak_holds` | DEVIATION | "every integer $M$ with $8\mid M$" (Lean: `[NeZero M]`); the letter $e$ both the exceptional datum and the base of the exponential | "$M\ge1$"; exponentials written $\exp(\cdot)$ |
| P2.S2.R16 | `...LogarithmicIntegralBounds.count_a` | EXACT | $U>0$, $Y>0$ required explicitly (Lean: all reals; the case $U\le0$ is discussed in the remark after the proof) | none |
| P2.S2.R17 | `UpperTheory.T3.smallOne` | EXACT | $C_{\mathrm{Lin}}$ is the witness of `exists_three_primes_one_mod_le_rpow` | none |
| P2.S2.R17a | `GlobalTheory.Hk.LFam` | EXACT | (F6), (F7) for $n\ge1$ (Lean: all $n$; at $n=0$ both are $0=0$, $0\le0$); $F_\chi$ only on $\operatorname{Re}s>\frac12$; $0<c_0\le1$ in the definition of exceptional sets (Lean `ExcZ`: any real $c$) | none |
| P2.S2.R17b | `GlobalTheory.Hk.RayCont.continuation_growth` | EXACT | (iv) restricted to $\operatorname{Re}s>\frac12$, the domain of $F_\chi$ in the paper (Lean: all $s$, with the junk value of the integral outside) | none |
| P2.S2.R17c | `GlobalTheory.Hk.LogDeriv.logDeriv_F` | EXACT | nothing | none |
| P2.S2.R17d | `GlobalTheory.Hk.LFamPos.positivity` | EXACT | nothing | none |
| P2.S2.R17e | `GlobalTheory.LogDerivZeros.main` | EXACT (stronger) | $C(\rho_1,\rho_2)$ is the witness of the Lean proof | none |
| P2.S2.R17f | `GlobalTheory.HkLocal.logDeriv_local` | EXACT (stronger) | $C_{\mathrm{loc}}=12\,C(\frac57,\frac67)$ is the witness of the Lean proof | none |
| P2.S2.R17g | `GlobalTheory.Hk.ZeroFree.zero_free_region` | EXACT (stronger) | (ii): $c_{\mathrm{zf}}=1/(4\cdot300C_{\mathrm{loc}}+400)$ is the Lean witness; (i) is `re_LSeries_le` with multiplicities and for $1<\sigma\le\frac74$ (Lean: $\sigma\le\frac32$, no multiplicities) | none |
| P2.S2.R17h | `GlobalTheory.Hk.RealZero.main` | EXACT (stronger) | $c_{\mathrm{ex}}=1/(100(C_{\mathrm{loc}}+1))$ is the Lean witness | none |
| P2.S2.R17i | `GlobalTheory.Hk.LFam.exp_sum_bounds` | EXACT (stronger) | $C_\vartheta$ is the Lean witness; integrability of $\vartheta_\chi$ stated (Lean's integral is total) | none |
| P2.S2.R17j | `GlobalTheory.Hk.RealChar.norm_F_one_ge` | EXACT (stronger) | exponent $45$ is the Lean witness | none |
| P2.S2.R17k | `GlobalTheory.Hk.LFam.real_zero_far_from_one` | EXACT (stronger) | $A_\beta=46$, $c_\beta=c_F/18000$ are the Lean witnesses | none |

## Details of the deviations

### P2.S1.R11 (file `P2_S1_b.tex`)

Printed (before): "... let $U_\Xi$, $B$, $\xi$, $Q_S$, $\eta$, $A$, $A_0$, $G$, $w$, $N=Q_Sqd$, $\mathrm{art}$ be as there, and let $\mathrm{pr}_B\colon A\to B$ be ...". "There" is P2.S1.R03, whose setting lists $U_\Xi$, $B$, $Q_S$, $\eta$, $A$, $h$, $A_0$ and refers to P2.S1.R02; in P2.S1.R02 the homomorphism $(\mathbb Z/Q_S)^\times\to B$ is called $\beta$, and no object $\xi$ exists in either result. The proof of R11 uses $\xi$ ("(P1) By the definition of $\xi$ and $\eta$ ...", "The map $\xi=\mathrm{pr}_B\circ\eta$ is surjective onto $B$").

Lean: `Formalism.HC.EvenGrp.xi : (ZMod (QS Ξ e))ˣ →* B Ξ` (the lift of `xiW` through `ZMod.unitsMap`), `ModData.eta = D.cl.prod D.ξ`, `ModData.p2 = snd ∘ subtype`; so $\xi$ is the second component of $\eta$, the map $\beta$ of P2.S1.R02. The three assertions (i) to (iii) agree with `AnyGrp.theta`, `theta_mem`, `prim_theta`, `keptInXp` (i), `exceptional_character_condition` with `psK = none` (ii), and `UpperTheory.Top.TwistForm`/`twistAny` with `tw ξ q d i j a = ξ a · (a/q)^i · (a/d)^j` (iii).

Change: the list no longer contains $\xi$; the statement now says "... let $\mathrm{pr}_B\colon A\to B$ be the restriction of the second projection $H_\nu\times B\to B$, and put $\xi=\mathrm{pr}_B\circ\eta\colon(\mathbb Z/Q_S\mathbb Z)^\times\to B$, the second component of $\eta$ (the surjective homomorphism of P2.S1.R02)." The proof is unchanged and now reads correctly.

### P2.S2.R07 (b) (file `P2_S2_a.tex`)

Lean (`GlobalTheory.Lin.Repulsion.repulsion`): `∃ c, 0 < c ∧ ∀ q χ₁ χ β L ρ, χ₁ ≠ 1 → χ₁^2 = 1 → β < 1 → 1/2 ≤ β → LFunction χ₁ β = 0 → LFunction χ ρ = 0 → 1/2 ≤ ρ.re → ρ.re < 1 → (χ ≠ χ₁ ∨ ρ ≠ β ∨ 2 ≤ ord χ₁ β) → Real.log (q * (|ρ.im| + 2)) ≤ L → c * Real.log (c / ((1 - β) * L)) / L ≤ 1 - ρ.re`.
The printed statement has the same hypotheses, quantifiers and constant. It used the Lean name $L$ for the real parameter in the sentence "... or $\operatorname{ord}_\beta L(\cdot,\chi_1)\ge2$. Then for every $L\ge\log(N(|\operatorname{Im}\rho|+2))$ ...", where $L$ is also the $L$-function (fault (d)).

Change: the real parameter is now $\lambda$ ("for every real $\lambda\ge\log(N(|\operatorname{Im}\rho|+2))$: $1-\operatorname{Re}\rho\ge c\log(c/((1-\beta)\lambda))/\lambda$"), as in P2.S2.R14. In the proof of (b) the words "with $L$" became "with $L=\lambda$" (the proof's own variable $L$ of the monotonicity step is kept). Part (a) agrees with `DeuringHeilbronnMB` as printed ($c_0,c_1,c_2>0$, $B\in\mathbb N$, $M\ge3$, $T\ge2$, `IsLZero χ ρ`, $(\chi,\rho)\ne(\chi_1,\beta_1)$).

### P2.S2.R12 (c) (file `P2_S2_a.tex`)

Lean (`ZeroSum`): `∃ κ, 0 < κ ∧ κ ≤ 1/20 ∧ ∀ C₁ A₁, 1 ≤ A₁ → ∃ c A C₀, 0 < c ∧ ∀ (M : ℕ) [NeZero M] Z m, 8 ∣ M → ... → ∀ y, 2 ≤ y → C₀ * log M * log (log M + 2) ≤ log y → ∑ χ, ∑ ρ ∈ Z χ, (m χ ρ - excW (eOf M) χ ρ) * y ^ (ρ.re - 1) ≤ A * etaOf M * Real.exp (-(c * log y / log M))`, with `eOf`, `etaOf`, `excW`, `IsExcPair`, `cZ = min (choose zFRDirichlet) (1/20)`, `InRegion cZ M β` (that is $\beta\ge1-c_Z/\log(2M)$).
The printed statement agrees in all hypotheses, the order of quantifiers ($\kappa$ fixed first; then $C_1$, $A_1\ge1$; then $c,A,C_0$) and the definitions of $e(M)$, $\eta(M)$, $\mathbf 1_M$. Two points:
1. "Let $M$ be an integer with $8\mid M$": Lean has `[NeZero M]` for a natural $M$; the printed range literally contained $M\le0$, where characters modulo $M$ and $e(M)$ (defined for $M\ge3$) do not exist.
2. The letter $e$ was used for the pair $e(M)$ and, in the conclusion, as the base of $e^{-c\log y/\log M}$ (fault (d)).

Changes: "Let $M\ge1$ be an integer with $8\mid M$"; the right side is written $A\,\eta(M)\exp(-c\log y/\log M)$.
Parts (a), (b) agree with `ExplicitS` and `SharpenS`. In (a) the paper fixes $\mathfrak m(\rho)=\operatorname{ord}_\rho L(\cdot,\chi)$; the Lean proof takes `exOrd χ = analyticOrderNatAt (exLF χ)`, which is that order at every $\rho\ne1$, so the clauses "$1\le m\rho$" and "$L'(\rho)\ne0\Rightarrow m\rho=1$" of `ExplicitS` are automatic. Not changed, noted only: (b) uses $\delta$ (a real in $(0,\frac12]$) next to $\delta_\chi$ (the indicator of the principal character, defined in the conventions of the section).

### P2.S2.R15 (file `P2_S2_a.tex`)

Lean (`PNTAPRelW`): `∃ c₃ A₀ C₀ : ℝ, 0 < c₃ ∧ ∀ (M : ℕ) [NeZero M], 8 ∣ M → ∃ e : Option (DirichletCharacter ℂ M × ℝ), (∀ p, e = some p → IsExcPair p.1 p.2) ∧ (e = none → ∀ χ₁ β₁, ¬ IsExcPair χ₁ β₁) ∧ ∀ (X : ℝ) (b : ℕ), 2 ≤ X → C₀ * log M * log (log M + 2) ≤ log X → b.Coprime M → |piAP X M b - mainAP e b X| ≤ A₀ * (exp (-(c₃ * log X / log M)) + exp (-sqrt (c₃ * log X))) * mainAP e b X`, with `liX X = ∫ t in 2..X, 1 / log t`.
The printed statement agrees. The extra condition $C_0\ge16$ is legitimate (the Lean statement for some $C_0$ implies it for every larger $C_0$) and removes the dependence on the total integral `liX` at arguments below $2$; this is said in the statement. Two points:
1. "for every integer $M$ with $8\mid M$": Lean has `[NeZero M]`; the printed range contained $M\le0$.
2. The letter $e$ was the exceptional datum and the base of the two exponentials (fault (d)).

Changes: "for every integer $M\ge1$ with $8\mid M$"; the two exponentials are written $\exp(-c_3\log X/\log M)$ and $\exp(-\sqrt{c_3\log X})$.

## Checks made for the results marked EXACT (Lean evidence in brief)

- P2.S1.R01: `Frame` (fields `e`, `ord`, `grp`, `h0`, surjectivity, `gen0`, `∀ k : ℤ, h0 (k • gen0) = 0 → k • gen0 = 0`); `o = ord / n0` with `n0 = addOrderOf a0` (exact division in a finite group); `cc = (c0,1)`, `c0 = (-1,-1)`, `iod = ((1,-1),1)`, `Psi = chD.ker`, `tau1 t = ((1,1),t)`, `tau2 t = ((-1,1),t)`, `Xp/Xm = {θ | TrivialOnFirstFactor θ ∧ θ iod = ±1}`.
- P2.S1.R02: `EvenGrp.Good m := m ∣ lcm (2^(e+2)) M ∧ 2^(e+2) ∣ m ∧ ∀ u unit mod lcm, u.val ≡ 1 [MOD m] → xiW u = 1`, `QS = Nat.find`; `card_B`, `xi_surj`; `AnyGrp.o_eq`; `ordAny : ∃ c e0, 1 ≤ c ∧ c ≤ card Ξ ∧ ∀ e ≥ e0, ord = c * 2^e`; `QS_dvd_mul`; `QS_le (h : 4 * M ≤ 2^e)`; `exact_data (he : 1 ≤ e)`; `twoGroup`.
- P2.S1.R03: `ModData.art = (sgnN q, sgnN d, toA ∘ unitsMap * w ∘ sgnN q)`; `AnyGrp.host` needs `HostHyp q d`, `Coprime M (q*d)`, `2 ≤ e`, `∀ l prime, l ≠ 2, l ∣ M → jacobiSym (-d) l = 1`; `HostRaw.Exact`; `KerChi`; `IsChiField`; all as printed.
- P2.S1.R04 to R08, R10: the fields of `HostDer` (proved for every raw host by `HostRaw.der`, no extra hypothesis) and the recap (RH1) to (RH9) against `HostRaw` field by field; `ordCompl[l] condN` is $N'_\ell$; `IsArithFrobAt ℤ σ P` is the printed Frobenius condition.
- P2.S1.R09: `rho U f = #(KK N f \ U) * φ(f) / φ(N)`, `SS = ∑ m ∣ N, Λ m * rho U (N/m)`, `log_rd`, `abel`, `log_index_le`, `SS_le`, `le_SS`, `half_le_rho`, `rho_le_half`, `HostDer.discr_primes`, `rd_ge`, `rd_le`, `rd_sq_ge`.
- P2.S1.R11a: `AbF`, `AbF.ker`, `deg`, `HasMu`, `cyc m = ⟨max m 1, ⊥⟩`, `ofChar`, `IsAbField`, `IsCompField`, `IsChiField`, `PrimePair`, `PageN`, `IsLayer` (unfolded through `IsCyclotomicExtension {l^k}`), `HasMuQ`, `pK`, `hStar`, `Kstar`, `pOne`, `Bchi`, `Lchi`, `condF`. `jacobiSym a b` for even `b` is the product of `legendreSym`, and `legendreSym 2 a` is $1$ for odd and $0$ for even $a$: this is the printed convention for $(\frac u2)$.
- P2.S1.R12: `fieldChi` with `FieldRows` unfolded (`psQ`, `sqq`, `QS_exact`, `QS_le`, `o_pow`, `q_ne_three`, `split_small`, `small_le`); witnesses `c` of `ordAny` and `max e1 (max 2 (max (4N) (64·card)))`.
- P2.S1.R12a: `isCMField_of_isChiField` (`q.Prime`, `q % 4 = 3`), `conductor_bounds_of_isChiField` (`0 < q`, `0 < d`), `HV.Host` (`2 ≤ ex`, `PrimePair`), `Host.N`, `Host.H`, `Chr.HasLevel`.
- P2.S2.R01: `ZFRDirichlet` with `InRegion`, `IsLZero` (the point $s=1$ for the principal character is excluded in Lean as in the paper); `page_across`; `exists_dirichletLFunction_zero_gap_near_one`; `ExceptionalPair.main` with `IsExc`.
- P2.S2.R02, R03, R11, R08, R05, R13, R14, R16: `SiegelLower`, `ExcBound`; `exists_prod_abs_sub_ge_on_segment`; `count_bad`, `ZeroDensityBox`, `ZeroFreeBox`; `LogDensityM`, `LogFree.zero_density` with `zerosBox`, `ord`; `DHTuran2`, `powerSum_second_main`; `ExplicitFormulaWith`, `ZerosBelow`, `ZerosWindowWith`, `ZerosNear`, `explicit_formula_right`; `psi_thin`, `NoExc`; `count_a`, `admitted`, `PPset`.
- P2.S2.R17 to R17k: `SmallOne`, `exists_three_primes_one_mod_le_rpow`; the structure `LFam` field by field and `aChi`, `lamChi`, `res`, `mel`, `F`, `psi`, `ell`, `ExcZ`; then each root as listed in the table, including the witnesses of all explicit constants.

## Not checked

- P2.S1.R11a (5): the notion "admissible at $(\varepsilon,Y)$" is defined in P2.S3.R01 (another batch); only the existence of that definition was confirmed, not its agreement with `UpperTheory.Top.WinPair`.
- Objects defined in Part I and only referred to here (the raw host of P1.S5.R09, $\chi^*$ and $\Lambda_\psi$ of P1.S2.R02, the ramp sum of P1.S2.R01, the conventions on $L(s,\chi)$ of P1.S1.R02) were not re-audited against Lean; the recap (RH1) to (RH9) printed in `P2_S1_a.tex` was compared with `HostRaw` and agrees.
- The printed proofs (in particular those of the strengthened forms of origin C and R in `P2_S2_a.tex`) were not refereed; where a strengthening is an explicit constant of a result of origin F it was compared with the witness in the Lean proof body.
