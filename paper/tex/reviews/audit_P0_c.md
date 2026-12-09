# Statement and proof audit, batch P0_c

File audited and edited: `E:/Riemann Hypothesis/paper/tex/sections/P0_S2_b.tex` (units P0.S2.R04d to P0.S2.R06).
Source of truth: the Lean archive `E:/Riemann Hypothesis/lean-archive/lean/src` (read with `rhq.py sig/src/file`, `rhx.py find/users`).
Pre-audit copy of the file: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P0_c/P0_S2_b.before_audit.tex`.
Build after the edits: `python build_section.py sections/P0_S2_b.tex --name P0_S2_b_audit` gives OK, 23 pages,
0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt, 143 undefined references,
all of them to labels of other files (the only P0.S2 labels among them are R01 to R04c of `P0_S2_a.tex`). The
pre-audit copy compiled the same way had 127 undefined references and also 0 overfull boxes above 10pt.

Verdicts use the rubric of the assignment: EXACT, DEVIATION (differs, statement stays true), WRONG (false, ill-defined
at some point of its range, or not what Lean proves). Three of the four WRONG verdicts are of the kind "ill-defined at a
boundary point of the range because a Lean totality convention was carried over silently"; none of them changes a
statement that the paper uses.

## STATEMENTS

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P0.S2.R04d | `Formalism.BasicNotions.ParameterChoice'` | WRONG (one boundary point; the 23 constants and 65 conditions are EXACT) | The appended "window for $s_g$" was stated for every real $C_0$; the quotient $x^{-C_F}/C_0^2$ is undefined at $C_0=0$ in the paper's conventions (Lean `SgWin` reads it as 0). (P30) uses the real power $\eta_F^{-C_\Delta}$ of a number that R04a only declares real. | Window stated for $C_0\ne0$, with the Lean reading of $C_0=0$ recorded; (P30) notes $\eta_F>0$ by (P54). |
| P0.S2.R04e | `Formalism.BasicNotions.ParamsT` | EXACT | nothing | nothing |
| P0.S2.R04e.L1 | `Formalism.BasicNotions.ParamsT.order_ge_max_linear_square` | EXACT | $s_*=r+6$ has no Lean root; it is proved in the text (correctly) | nothing |
| P0.S2.R04f | `Formalism.MainNotions.FamP.cPre` | WRONG (two boundary points; content otherwise EXACT) | (5): $\mathrm{St}(C_{T2},C_8,p,\mathsf m,\mathsf l)$ was defined for all real $\mathsf l$ with $c_{LL}=\mathsf l^{-1}$, and the tier $c_{\mathrm{last}}(C)\ni c_{LL}^{-1}$ for every package; both are undefined at $0$ (Lean: `l⁻¹`, `C.P.cLL⁻¹` with $0^{-1}=0$). (1)(e): "Two of them enter" but three constants ($\mathrm{La},\rho,C_N$) occur; $N_1$ attributed to Part VII, while `P0_S2_a.tex` (F18) defines it as the long-window bound $N_G$ of Part II. Thresholds written $K$. | $\mathsf l\ne0$; tiers and largeness of a package for $c_{LL}\ne0$, "standard" requires $c_{LL}\ne0$ (implied in Lean by $c_{LL}^{-1}\ge1$); (1)(f): one sentence added saying why the three inequalities hold in every family; "Three"; $N_1$ pointed to R03 (F18) and P2.S5.R03a; thresholds in bold as in `P0_S2_a.tex`. |
| P0.S2.R04f.L1 | `Formalism.MainNotions.FamP.large_sup` | EXACT (stronger form, proved) | (i) Lean has the equivalence for families and only one direction for packages (`GlobalTheory.Fc.large_of_sup`); (ii) Lean `exists_std_large` is existential, the text names the witness $\mathrm{St}(\dots)$. Both extras are proved in the text. | Bold thresholds; "(or a package with $c_{LL}\ne0$)"; the sentence saying which $C_F$ is meant. |
| P0.S2.R04g | `GlobalTheory.EX.Val` | EXACT | (V15) and (3) wrote $C_F$ and $\Gamma$ without saying whose constants (Lean: `C.P.CF`, `GamL L` with `L.CGam`); (2) pointed to "R02 (4), first line" for the three rank windows, but the window of $k$ is on the second line there. | Both made explicit; the three windows written out. |
| P0.S2.R04g.L1 | `GlobalTheory.EX.szRow_and_imp` | EXACT | nothing | nothing |
| P0.S2.R04h | `GlobalTheory.Fc.Par` | EXACT | Thresholds written $K_0$; the displayed quantifier ladder omitted "$\ge c_1$", "$\ge c_2$". The repaired definition of "realises" was verified: it has both conditions of `ChGood` (see details). | Bold $\mathbf K_0$; ladder completed. |
| P0.S2.R04h.L1 | `GlobalTheory.Fc.ParEv.and` | EXACT | nothing in the statement | Bold thresholds in the proof (see PROOFS). |
| P0.S2.R04h.L2 | `GlobalTheory.Fc.validForConstructedPointClasses_eventuallyWorkingClass` | EXACT (equivalent reformulation, conclusion for every subclass) | Lean concludes "`Row0 Q (EvC R)`": there is `E` with `RowE` and, for every class with a selection (`IsSel`), `Closed (W3 𝒜) ...`; the text unfolds this with `E = R` and states closedness on every subclass of the class (`W3 𝒜 ⊆ 𝒜`). | Bold threshold in the proof and in the remark after it. |
| P0.S2.R04i | `Formalism.CohomologicalDescent.LogSmallConstantBounds.SizeData₂` (with `Par`, `Par.Hyp`, `Par.Large`, `Par.Excl`, `depth`, `cW`, `Inputs`, `NoWindow`, `IlInd`, `d0`) | WRONG (ill-defined outside the admissible range; all formulas EXACT) | (1) defined $w_\flat=b'/(xn)$, $\ell^*$, $\ell_J$, $k_{\max}$, $\varkappa(l)$ for every list with $n,k,\dots\in\N$, $x,L,\dots\in\R$: denominators can vanish, $\log(3\mathrm h)$ can be undefined, and Lean's `⌊·⌋₊` is 0 on negatives. "Large" and the weight-data expressions `depth`, $c_W$, (I1) to (I9) were likewise stated for arbitrary lists. | "Basic conditions" (the first twelve conditions of `Par.Hyp`) introduced; shown that they make every expression meaningful ($L>0$, $\mathrm h>1$, $\ell^*>0$); admissible = basic + the two $\ell^*$ inequalities (same 14 conditions as Lean); "large" defined for admissible lists; (2), (3) stated for lists with the basic conditions; Lean's total reading recorded; bound variable $d'$ renamed $\nu$. |
| P0.S2.R04i.rem | `Formalism.CohomologicalDescent.LogSmallConstantBounds.TotalElementary` | EXACT | The text assumes $\pi(y)<1.26y/\log y$ ($y>1$) with a citation; Lean states exactly this as the hypothesis `PrimeCountingBound` of `TotalElementary` and, in addition, proves it (`prime_count_bound`, `Formalism.CohomologicalDescent.Top.prime_count_bound_rs`) and applies the estimate with it (`GlobalTheory.sum_exponent_log_le_of_cut`). | One sentence added saying how Lean states and discharges the assumption. Citation left untouched: NOT CHECKED. |
| P0.S2.R05 | `Formalism.HN.slope` (with `muDef`, `muMaxDef`, `muMinDef`, `muMax`, `muMin`, `IsSat`, `zl`, `F.covol`, `F.slope`, `F.quot`, `realize`, `fcoord`, `HN.ht`, `DivisionValues.lcv`, `htMap`, `opNormAt`, `HLat`, `HLat.Good`) | DEVIATION | All formulas agree. $\mumax(N)$, $\mumin(N)$ need $N\ne0$ (Lean: `sSup ∅ = 0`) and finiteness of the sup/inf (Lean: `sSup`/`sInf` of an unbounded set is 0); the text had neither, and its list of Lean conventions omitted these two and "quotient by rank 0". | $N'\ne0$ for slopes, $N\ne0$ for $\mumax,\mumin$; non-emptiness and boundedness proved in two lines (Minkowski, covolume of a quotient by a saturated sublattice); the list of conventions completed. |
| P0.S2.R05.rem | `Formalism.BasicNotions.bridge_hn_mu` | EXACT ((i)); (ii) is expository, not formalized | nothing | nothing |
| P0.S2.R06 | (none: table of notation) | WRONG (false sentence) | "A letter has one meaning throughout; the letters $x,\eps,b,a,m,k,t,n,f,r,o,q,d,u,u_0,j$ are never used in another sense" is false: $t\in\Top$ (declared in R04a); $u$ a class in $A$ in Theorem B (P0.S1.R05) and a word; $o$ printed for the order of $\psi$ (macro `\ord`) and for $n/n_0$; $n$ a summation index (R01); $b$ a basis in R05. Table rows: thresholds $K$, $N_1$ "Part VII". | Sentence replaced by an accurate list of the second meanings that occur in Part 0; rows for $\mathbf K,\mathbf K^\sharp,\mathbf K_0$ and $N_1$ aligned with `P0_S2_a.tex`. |

Counts: 15 numbered results; 10 EXACT, 1 DEVIATION, 4 WRONG (3 boundary ill-definedness, 1 false sentence in a remark).

## PROOFS

| proof | Lean bodies read | verdict | what I changed |
|---|---|---|---|
| P0.S2.R04e.L1 | `ParamsT.order_ge_max_linear_square`, `nW_40`, `nW_even`, `four_dvd_nP` | correct | nothing. ($4D_p+4\le40(D_p+2)$, $D_p^2\le11D_p^2$; $f\ge2$, $r\ge2m+2\ge6$, $fr(r+1)\ge84$; $8\mid n_W$; $n_P=4(2fr+1)$; $r$ odd so $r+6$ is the only odd integer in $(r+5,r+7]$.) |
| P0.S2.R04f.L1 | `FamP.large_sup`, `FamP.Large.mono`, `Fc.large_of_sup`, `EX.exists_std_large`, `stdConst`, `stdConst_cPre/cMid/cLast` | repaired (wording) | (i) "c a constant of the family" was inexact ($\CH$ and $c_{LL}^{-1}$ are tier entries, not constants): now "an entry of a tier"; said which half Lean has for packages. (ii) growth constants listed by name with the Lean pointer. The choice of $p$, then $\mathsf m$ from $c_{\mathrm{out}}(p)$, then $\mathsf l$ from $c_{\mathrm{out}}(p)\frown(\mathsf m,\dots,\mathsf m)$ is the Lean proof (`stdConst CT2 C8 p 0 0`, `stdConst CT2 C8 p m 0`); the displayed list $c_{\mathrm{out}}(p)$ was checked entry by entry against `FC.cOut` and `stdConst`. |
| P0.S2.R04g.L1 | `SzRow.and`, `SzRow.imp`, `szRow_and_imp` | correct | nothing |
| P0.S2.R04h.L1 | `ParEv.and`, `ParEv.mono`, `EvP.and`, `EvP.mono`, `large_of_sup` | repaired (expanded) | (i) rewritten so that the order of the choices ($\min\eps_0$; $\max$ of the thresholds; for each large standard package $\max(c_1,c_1')$; for each $c_D$ above it $\max(c_2,c_2')$) is explicit. (ii) was a one-line sketch; now the auxiliary statement $\mathcal Q^\flat(\kappa)$ is introduced and both assertions are reduced to (i), exactly as `EvP.and = (ParEv.and ..).mono ..` and `EvP.mono = ParEv.mono ..`. |
| P0.S2.R04h.L2 | `validForConstructedPointClasses_eventuallyWorkingClass`, `Row0`, `Row`, `RowE`, `IsSel`, `Built`, `EvC`, `W3`, `w3_a`, `Closed` | correct | notation only (zero threshold spelled out). The proof proves the statement as printed; the unused hypothesis is flagged in the text, as in Lean (it only provides the `RowE` component). |
| P0.S2.R05.rem (i) (argument inside a remark) | `bridge_hn_mu_holds` | correct | nothing |
| P0.S2.R04g, paragraph after the definition (argument) | `Val`, `HCVal` | repaired | "$S_c\le u_0-v_0\le2S_c$" needed $S_c\ge\tfrac12$; reason added ($S_c=4k\Delta_x$). |

No proof is open. `needs_proof_repair` is empty.

## Details: WRONG and DEVIATION

### P0.S2.R04d (window for $s_g$)
Lean (`Formalism/LocalRingCardinality/DataParams.lean:297`):
`def SgWin (P : ParameterChoice' D L) (C0 : ℝ) : Prop := L.sc.x ^ (-P.CF) / C0 ^ 2 ≤ sgS D ∧ sgS D ≤ L.sc.x ^ (-P.CF)`,
with `sgS D = D.what₂.Dstar / (∑ u, (D.duS u : ℝ))`. `C0` is unrestricted; for `C0 = 0` the left side is `0`.
The text said "a real number $C_0$" while `P0_S2_a.tex` R01a (iv) asserts that all denominators of R04a to R04i are
positive except in $s_g$. Now: "$C_0\ne0$", and the Lean reading of $C_0=0$ ($0\le s_g\le x^{-C_F}$) is recorded.
`SgWin` is used nowhere else in the archive (grep over every directory of `lean/src`).

All 23 constants (`CkLow … CccK`, each with its `_pos` field; order of `parConsts`) and all 65 conditions were
compared one by one with the structure, after unfolding `jG = 5`, `Nstar = 2 n δ1`, `R0 = n x^(-eps)`,
`condE = QS*q*d`, `lA`, `lStar`, `h0 = etaSz/m`, `qSig = m`, `Mrt = r + m t`, `gapS`, `rhoP`, `nW`, `wj`,
`Host.MuCond` (exponent `(e τ).num`, an integer by `HCParam.e_int`), `Host.emb = φ₀ ∘ gal⁻¹`, `Host.topPlaces`,
`Host.cls = primeClass` (`splitK` iff `p ∉ QS.primeFactors`, `p ≠ q`, `p ≠ d`, `jacobiSym (-d) p = 1`):

| (P) | Lean field | (P) | Lean field | (P) | Lean field |
|---|---|---|---|---|---|
| P1 | `qd_pow` | P23 | `bT_le` | P45 | `teta` |
| P2 | `logq_ge` | P24 | `topPlace_first_bound` | P46 | `mteta` |
| P3 | `logDerivative_le_power` | P25 | `lows_far` | P47 | `mSeta` |
| P4 | `k_low` | P26 | `X''_ratio` | P48 | `Neta` |
| P5 | `k_up` | P27 | `cloud_place_bound` | P49 | `eta2` |
| P6 | `radius_ge_sqrt_ratio` | P28 | `uk_extreme` | P50 | `rbS` |
| P7 | `k_ge_m2L` | P29 | `w''_ge` | P51 | `lstar1` |
| P8 | `k_ge_mx` | P30 | `Del_ge` (4 clauses) | P52 | `lstar2` |
| P9 | `klogk` | P31 | `Del_count` | P53 | `words_le` |
| P10 | `logf_le` | P32 | `logDel` | P54 | `etaF_eq` |
| P11 | `log_sq_conductor_le` | P33 | `kS_le` | P55 | `g_Y` |
| P12 | `loglogb` | P34 | `bm_le` | P56 | `g_norm` |
| P13 | `flogk` | P35 (a)-(j) | `h0_ge` (10 clauses) | P57 | `g_mod` |
| P14 | `eta_le` | P36 | `heightBound_ge_rank_cubic` | P58 | `pde_mod` |
| P15 | `condE_le` | P37 | `heightBound_ge_degree_power` | P59 | `pde_split` |
| P16 | `TT_card_le` | P38 | `em_win` | P60 | `pde_ne` |
| P17 | `rho_le` | P39 | `nodes_gap` | P61 | `pde_log` |
| P18 | `S_le` | P40 | `e_centred` | P62 | `level_split` |
| P19 | `Del_le` | P41 | `sig_gaps` (3 clauses) | P63 | `ccK_log` |
| P20 | `Lw_j` | P42 | `nW_ge` | P64 | `e_mu` |
| P21 | `Lw_le` | P43 | `logeta` | P65 | `ccK_le` |
| P22 | `jetIndex_le_log` | P44 | `t_le_eta` | | |

Every inequality, exponent and integer constant agrees (among them $2C_t+5$, $\eps_z/6$, the exponents 36/150, 19/5,
$9/2$, $3/2$, 10; the numbers 12, 8, 4, 6, 3, 120, 16, 7; `(D.R.r + 6) + 1` = $r+7$ in (P36)). The side claims of
the paragraph after the definition (which (P) repeat (Z) verbatim, (P38) = (P40) at $j=m-1$, $C_{pde}$ in no
condition, $C_{j_0},C_{YL},C_{ccK}$ in one each) were checked against the printed (Z) of `P0_S2_a.tex` and the Lean.

### P0.S2.R04e (EXACT; one-by-one comparison done)
Data `TO nWn nP Dp s : ℕ`, `PP : ℝ`; constants `CP ≥ 1`, `eP ≥ 12`, `Cp ≥ 1`, `Cb ≥ 0`, `cTO`, `ChT ≥ 1`, `CbN ≥ 1`.

| (T) | Lean field | (T) | Lean field | (T) | Lean field |
|---|---|---|---|---|---|
| T1 | `PP_eq` | T13 | `TO_eq` | T25 | `Del_gap` |
| T2 | `Dp_eq` | T14 | `TO_ge` | T26 | `heightBound_ge_order_sq` |
| T3 | `PP_poly` | T15 | `TO_PP` | T27 | `heightBound_ge_precision_degree` |
| T4 | `Dp_poly` | T16 | `TO_nW` | T28 | `heightBound_ge_precision_cubic` |
| T5 | `TO_poly` | T17 | `TO_40` | T29 | `heightBound_ge_order_product` |
| T6 | `nW_win` | T18 | `TO_11D2` | T30 | `log_bound_le_sqrt` |
| T7 | `nW_dvd` | T19 | `order_ge_rank_bound` | T31 | `TD2'` |
| T8 | `PP_nW` | T20 | `TO_PP'` | T32 | `b_ge` |
| T9 | `nW_le` | T21 | `precision_cube_order_sq_le` | T33 | `s_odd` |
| T10 | `nW_lo` (3 clauses) | T22 | `precision_cube_order_sq_le_sqrt` | T34 | `s_lo` |
| T11 | `split` | T23 | `TO_Dk` | T35 | `s_hi` |
| T12 | `nP_eq` | T24 | `Del_TO` | | |

All 35 agree, including `zBase = f r L`, `r.choose 2`, `⌈x ^ cTO⌉₊`, `2 * (2 * 5 ^ 4 * r) * (Dp + 1)`, and the
truncated `D.R.k - 1` of (T10), harmless since $k\ge5$.

### P0.S2.R04f
* `GlobalTheory.EX.stdConst (CT2 C8 p m l : ℝ) : FC` sets `cLL := l⁻¹` for every real `l`; `FC.cLast` contains
  `C.P.cLL⁻¹` for every `FC`. In Lean `0⁻¹ = 0`. `Std C` contains `∀ c ∈ C.cLast, 1 ≤ c`, which in Lean forces
  `cLL ≠ 0`. The paper now restricts $\mathrm{St}$ to $\mathsf l\ne0$ and the tier $c_{\mathrm{last}}(C)$ to
  $c_{LL}\ne0$, and says so. The Lean proof of `exists_std_large` evaluates `stdConst CT2 C8 p 0 0` only to read off
  `cOut`, which does not depend on `m`, `l`; the paper's proof writes $c_{\mathrm{out}}(p)$ explicitly and does not
  need $\mathsf l=0$.
* (1)(f) is exact as it stood: `ErrC.Large (c) := 12 ≤ c.c6 ∧ 3 ≤ c.dig ∧ 10 ≤ c.g` is the field `large` of
  `ErrDefs` (`Formalism/LocalRingCardinality/DataErr.lean:208`), `ErrDefs … cX.err` is the field `err` of `Extra`,
  and `FamP.ex` supplies `Extra` at every point with `x1 < x`; such points exist (`Win_unb`, `Ix_win`). So
  $c_{E,6}\ge12$, $c_{E,\mathrm{dig}}\ge3$, $c_{E,g}\ge10$ hold in every family. I added this reason to the text.
  (Warning for other auditors: `rhx.py users Formalism.BasicNotions.ErrC.Large` reports 0 users, because the uses
  are written with dot notation, `c.Large`; a negative answer of `users` is not evidence.)
* `G.La K s = K.La * N1 s ^ 2 * log s.a`, `G.rhoB = 4 * Nstar * x^eps * La / k + K.rho * K.CN * log x * La / k`,
  `N1 s = orbitWindowCount (rG s) s.delta1 (hG s) s.x` (≥ 1 by `Pf14.one_le_orbitWindowCount`): this is the number
  that `P0_S2_a.tex` (F18) calls the long-window bound $N_G$ of Part II (P2.S5.R03a); the pointer was aligned.
* Checked and found exact: the 15 names and order of `G.Consts` with `GK_nonneg`; `cPre` (1), `cOut` (16),
  `cMid` (10), `cLast` (32) entry by entry for `FamP` and for `FC` (last entry of `FC.cOut` is `Cpde`);
  `FamP.Large` (the `True` is the unused fourth component `TransportedAlt.t`); `TransportedAlt.sup`, `.le`;
  `FamP.fixed`; `FC.Fixed` (contains `Ct = 401`) and `Std` (twelve equalities, `1 ≤ Cpde`, `1000 ≤ CP`, entries of
  `cMid CF` and `cLast` ≥ 1); `FC` has two further reals `Cdg`, `C5` and `full : Prop`; (6) against
  `exists_famP_of_kits` (`Fm.cOut = C.cOut.set 15 C.P.Cpde`, `Fm.Co = C.P.Cpde`), `DC.setTu`, `DC.DesignChoices`
  (`Fm.CF = CH`, `cT eps Fm.CYL ≤ Fm.CTu`), `cTmin 9 = 46`; the list "belong to no tier".

### P0.S2.R04i
`Par` has `k m t f n Nr : ℕ`, `L x b' η S : ℝ` with no constraints; `Par.w''`, `Par.lstar`, `Par.lJ`,
`Par.kmax = ⌊2 * P.b / P.lstar⌋₊`, `Par.kap l = ⌊P.h / ((l : ℝ) - 1)⌋₊`, `Par.Excl`, `Par.Hyp` (14 fields),
`Par.Large` (5 fields) are total functions of an arbitrary `Par`. The printed formulas, the 14 + 5 conditions,
`depth`, `cW` (with `IlInd`, `d0`), the nine fields of `Inputs` (`card_ι`, `card_Sp`, `boundA`, `boundW`, `thinA`,
`thickA`, `cloudA`, `shapeT`, `widths`) and `NoWindow` agree with Lean term by term. The fault was only that the
quotients, the logarithm and the floors were written for every list. Under the first twelve fields of `Hyp`:
$k\ge m\ge1$, $t\ge6$, $f\ge1$, $\eta\ge t$, so $b\ge\eta t^3fk^3\ge t^4>1$ and $L>0$; then every denominator is
positive, $\mathrm h>1$, and `⌊·⌋₊` is the ordinary floor. Lean's `Hyp` and the paper's "admissible" therefore
coincide (if one of the twelve fails, both are false). `Large` is used in Lean together with `Hyp` in every
statement of `MertensReciprocalElementary.lean`; the paper now defines "large" for admissible lists.

### P0.S2.R05
`HN.muMax ρ L = sSup {t | ∃ N ≤ L, N ≠ ⊥ ∧ slope ρ N = t}`, `HN.muMin ρ L = sInf {t | ∃ N, IsSat ρ L N ∧ N ≠ L ∧
F.slope (F.quot (zl ρ L) (zl ρ N)) = t}`, `F.slope L = (-log (covol L)) / rk L`,
`muDef = 2 * slope - log 2 + logDisc K / finrank ℚ K`, `ht = 2 ^ (nPl K * rkK L) * |discr K| ^ (-(rkK L)/2) * covol`,
`lcv = (2 / finrank ℚ K) * log ht`, `htMap = (1 / nPl K) * ∑ v, log (opNormAt … ^ 2)`,
`opNormAt = ‖(X' v)⁻¹ * [φ]_v * X v‖`, `Good = (∀ v, IsUnit (X v).det) ∧ L.FG ∧ span K L = ⊤`. All printed formulas
agree (for totally complex $\mathbb K$, `nPl = r_2`). For $N=0$ the set of slopes is empty; and the paper's
conventions (R01 (4)) give no value to a sup or inf that is not finite. Added: $N\ne0$; a two-line proof that the
sets are non-empty and bounded on the correct side; the two Lean conventions in the list.

### P0.S2.R06
Evidence for the false sentence, all inside Part 0: `P0_S2_a.tex` R04a ("the letter $t$, when bound by $t\in\Top$
… is an element of $A$; otherwise it is the third rank"); `P0_S1.tex` line 94 ($\gap(u)$, $u\in A$) against
"words $u$"; `macros.tex` line 48 (`\newcommand{\ord}{o}`) against $o=n/n_0$ (R02 (2)); `P0_S2_a.tex` R01 (2), (4)
(summation index $n$); R05 of this file (basis $b$, framed lattice $A$, module $N$). The sentence now lists these.

## The definition of "realises" in P0.S2.R04h (editors' question)
Lean: `Par.Of κ K := K.C = κ.C ∧ K.cD = κ.cD ∧ K.ch = κ.ch ∧ K.s.eps = κ.eps ∧ ChGood K.s K.C κ.C5 κ.c6 κ.Cb K.cD K.ch K.P K.a K.b K.c`,
and `ChGood` has exactly two fields: `ok : ChOK s C cD ch P (DC.q0H P.H) a b c` and
`host : HostGood s C.P.Cpde C5 c6 Cb P.H (DC.q0H P.H)`. The printed definition has both: "the admissibility
conditions of the context hold also when its auxiliary prime is replaced by the extra prime $q_0$ of the host" and
"the host is good at the scale with the constants $C_8=C_{pde}(C)$, $C_5$, $c_6$, $C_{\mathrm{bad}}$ and the extra
prime $q_0$". `DC.q0H H = sInf {p prime, p % (rPrH H * (QS q d)) = 1, p ∤ N(ccK)}` with `rPrH` a prime, which
matches "the least prime $\equiv1$ modulo a certain multiple of $Q_Sqd$ that does not divide $N(\mathfrak c_K)$".
`Ctx` (scale, standard package, `cD`, `ch`, pre-choice, `q1`, `a`, `b`, letters `c`, `ok : ChOK … q1 …`, `Lv` with
three equations), `ParEv`, `EvP`, `Par.Pos`, `Link` (seven fields), `Link.csz`, `Link.host` agree with the text.
The repaired definition is correct.

## Threshold notation
`P0_S2_a.tex` writes a threshold $\mathbf K=(K_{\mathrm{pre}},K_{\mathrm{mid}},K_{\mathrm{last}})$, $\mathbf K_0$
with components $K_{0,\mathrm{pre}},\dots$, $\mathbf K^{\sharp}$, and "$\mathbf K$-large". This file now does the
same everywhere (R04f (4), R04f.L1 and its proof, R04h (2), R04h.L1 proof, R04h.L2 proof and the remark after it,
the table of R06). The concatenation symbol $\frown$ was kept (it is used by Parts III, VII, XIV); R04f (4) says
that R03 (d) writes the same list as a pair.

## NOT CHECKED
1. The bibliographic citation "Rosser and Schoenfeld, Illinois J. Math. 6 (1962), inequality (3.6)",
   $\pi(y)<1.25506\,y/\log y$ (left as it was, by instruction).
2. P0.S2.R05.rem (ii): the comparison with Bost's normalised Arakelov slope (the computation in the text is correct
   given the stated normalisation; the normalisation of the cited source was not checked), and the statement that
   the supremum in $\mumax$ is attained (cited to A.3.2).
3. P0.S2.R06: the rows of the table that describe objects defined outside `P0_S2_a.tex` and `P0_S2_b.tex`
   (Section 1 and Parts I to XIV), and whether further letters have second meanings outside Part 0.
4. The labels and titles of the forward references to Parts II, III, VI, VII, XIII, XIV (they are undefined when the
   file is compiled alone); the Lean objects behind them were read where a statement of this file depends on them
   (`HostGood`, `ChOK`, `Ctx`, `BPt`, `Built`, `IsSel`, `DQ.cls7`, `V4.Slot`, `exists_famP_of_kits`,
   `DesignChoices`), but the texts of those Parts were not.

## Remarks for the editors (outside the files of this batch)
* The letter $o$ is printed for two different numbers: the order of $\psi$ (`\ord`, macros.tex line 48) and the
  index $n/n_0$ of a frame (`P0_S2_a.tex` R02 (2)); both occur in `P0_S2_a.tex` (for instance in `C_0'=J+\ord+8\cond` of R04, level 6,
  and in `o\le C_o` of R03 (F13)). This cannot be repaired from this file.
* `P0_S2_a.tex` R01a (iv) says that all denominators in R04a to R04i are positive except in $s_g$. After this audit
  that is true of this file ($C_0\ne0$; $\mathsf l\ne0$, $c_{LL}\ne0$; basic conditions in R04i).
* `P0_S2_a.tex` (F18) and this file now give the same description of $N_1$.
