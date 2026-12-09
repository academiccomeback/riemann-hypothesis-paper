# Statement audit, batch P0_b: `paper/tex/sections/P0_S2_a.tex`

Units P0.S2.R01 to P0.S2.R04c (8 definitions, no printed proofs). Every printed statement was compared with the Lean declaration of the first root of its `\Lean` line and with the structures it unfolds to (`rhq.py src/file`, `rhx.py show/users`). Evidence marks: PR = Lean source read by me in this pass; NOT CHECKED = not traced.

Build after the edits: `build_section.py sections/P0_S2_a.tex --name P0_S2_a_audit` : OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 87 undefined references (all to other section files: P0.S1.*, P0.S2.R04d to R04i and their lemmas, P1, P2, P3, P6, P14, A.3.5), no overfull box above 10pt, no "Missing character".

## Table

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P0.S2.R01 | `Formalism.HC.ZeroFreeAll` | EXACT | Nothing in the three predicates (`PChar`, `PChar.ZeroFreeAbove`, `ZeroFreeOn`, `ZeroFreeAll`, `Deduction.CharFamily`, `Deduction.ZeroFree`). The exclusion of s = 1 for the trivial character is a declared difference and is equivalent to the Lean statement (PR `charFamily_LFunction_ne_zero_of_one_le_re`). The parenthetical list of total functions in (4) read as complete but omitted log of negative numbers and the derivative convention. | List in (4) made explicitly non-exhaustive ("among them") and two conventions added (log y = log |y| for y < 0; derivative 0 where not differentiable), the second being needed by the repair of R04 level 1. |
| P0.S2.R01a | `Formalism.BasicNotions.wj` | WRONG (false coverage claims; the four Lean roots themselves match) | (iv) "all denominators are positive, with the one exception of s_g" is false: `ParameterChoice'.SgWin` divides by `C0 ^ 2` with `C0 : ℝ` arbitrary. (i) omitted the base η_F of `Del_ge` (positive only through `etaF_eq`) and the auxiliary Y. The blanket scope "R04a to R04i" is false for the abstract record of R04i (`LogSmallConstantBounds.Par`, all fields arbitrary) and for packages (`Inhab.FC`, entry `cLL⁻¹`). | Scope restricted to R04a to R04h and to records of a point and of a family; (i) completed; (iv) now has two exceptions with their conventions and a complete list of reasons; closing sentence says that packages and the parameter lists of R04i are not covered. |
| P0.S2.R02 | `Formalism.BasicNotions.Scale` | DEVIATION (prose of item (5) only; items (1) to (4) EXACT) | (5) stated g_0, g_1 ∈ [(kb)^8, 2(kb)^8] as a general fact; this holds only at constructed points (`HostVal`). At a point with a parameter choice Lean gives `g_Y`; the size conditions alone give only `SizeG`. | Qualified in (5), in the same way as the referee had already done for Δ and h_0. |
| P0.S2.R03 | `Formalism.MainNotions.FamCore` | EXACT | All fields of `FamCore`, `FamP`, `Host`, `HostRaw`, `Frame`, `FamP.Large`, `TransportedAlt`, `Closed`, `DesignExists`, `ChosenE`, `Chosen`, `TuSize`, `DGamSize`, `FactDGam`, `FamCore.Windows` compared; hypotheses x > x_F are exactly where Lean has them. One sentence after (F18) could be read as an axiom ("The window set has λ-windows ... :"). | Reworded as a definition ("... has λ-windows ... if ..."; "not a condition on a family"). No change of content. |
| P0.S2.R04 | `UpperTheory.Top.designS` | WRONG (one ill-defined expression, level 1) plus two deviations (levels 2 and 9); levels 0, 3 to 8, 10, rules: EXACT; level 11: EXACT for the ledger, NOT CHECKED for "rows of the table of Link N" | Level 1: K_o(ψ) was printed as a sum over all ξ in Λ_ψ of \|L'/L(1,ξ)\|; the trivial character lies in Λ_ψ (`KSet.one_mem`) and L'/L(1,1) is undefined (R01 (2)); Lean's `koOf` has a junk term there. Level 2: c_30 is a function `List ℝ → CountingConstants` evaluated at c_out, not a constant; σ is defined at x > x_F only. Level 9: "x_1(ψ,ε,5)" does not match Theorem B, whose threshold is x_1(ψ,ε,c,C); Lean: `ch_core (max (eD+eL) 0 + 3) eps C ...` with C = 4. Letter p used for a real number in (7b) and for a prime in level 11. (7c): positivity needed for the last quantifier was not stated. | Level 1: sum over ξ ≠ 1, with the reason and the Lean convention. Level 2: c_30 described as a function, value fixed with c_out at level 7; c_Ic > 0; σ at scales x > x_F. Level 9: x_1(ψ,ε,c,4) with c = e_D+e_L+3 = 5, pointer to Theorem B, the two largeness conditions written out. (7b): note on the letter p. (7c): range of ε and the positivity hypothesis added. |
| P0.S2.R04a | `Formalism.BasicNotions.HCParam` | EXACT | Nothing. `HCParam`, `wj`, `D7` (fields used), `SData`, `ColumnsAtT`, `Xu`, `Tstar`, `D7.duS`, `ColumnChain.DGam`, `Rows.Data`, `Rows.Places`, `DivData`, `LevelStarExponents.*`, `zBase`, `lw` compared. | Nothing. |
| P0.S2.R04b | `Formalism.BasicNotions.SizeData₂` | EXACT | Nothing. All 63 fields of the structure and the derived definitions compared one by one. | Nothing. |
| P0.S2.R04c | `Formalism.MainNotions.SizesAt` | EXACT | Nothing. All 23 conditions and the conjunct on the split bound compared one by one (list below). | Nothing. |

Counts: 8 results; EXACT 5 (R01, R03, R04a, R04b, R04c), DEVIATION 1 (R02), WRONG 2 (R01a, R04). Text edited in 5 results (R01, R01a, R02, R03, R04); no proof is affected (the file has none), so no Ledger remark was needed.

## Details for the DEVIATION and the two WRONG

### P0.S2.R01a (WRONG as printed, corrected)

Lean roots: `wj` (`if h : j - 1 < D.R.m then (D.hc τ).e ⟨j - 1, h⟩ else 0`), `Ranks.rS = m / 2 - 1`, `Ranks.r = k + m - 1`, `Frame.o = ord / n0`. Items (ii), (iii), (v), (vi) agree with these and with the records.

1. (iv), second exception. `Formalism/LocalRingCardinality/DataParams.lean:297`:
   `def SgWin (P : ParameterChoice' D L) (C0 : ℝ) : Prop := L.sc.x ^ (-P.CF) / C0 ^ 2 ≤ sgS D ∧ sgS D ≤ L.sc.x ^ (-P.CF)`.
   `C0` is an arbitrary real; for `C0 = 0` the quotient is 0 by `div_zero`. The printed R04d (file P0_S2_b) says "a real number C_0". So "all denominators are positive, with the one exception of s_g" was false. Now stated as a second exception, read as 0 for C_0 = 0.
2. (iv), reasons. Added rd_E > 0 (denominator in log(2π/rd_E), `logOm`), d*_u ≥ 1 (`ColumnsAtT.duStar_pos`), and the positivity of the 23 constants (`CkLow_pos` ... `CF_pos`), which is what makes `cLL⁻¹` in `FamP.cLast` a true inverse for a family.
3. (i). `ParameterChoice'.Del_ge` contains `(D.R.k : ℝ) ^ CDel * (CDel * D.R.m) ^ 3 / D.div.etaF ^ CDel`; `DivData.etaF : ℝ` has no sign condition, positivity comes from `etaF_eq : D.div.etaF = CetaF * L.sc.x ^ (-CF)` with `CetaF_pos`. `g_Y` has `Y ^ (1/4)` with `(k b)^8 ≤ Y`; `PairRow`/`X1`/`X2` have `Y ^ (eps/5)` with `x^(1/J) ≤ Y`.
4. Scope. I read `ParameterChoice'` (all fields), `ParamsT` (all fields), `Val`, `HCVal`, `HostVal`, `HostGood`, `Std`, `stdConst`: no further use of a totality convention in records attached to a point. Not so for (a) `Inhab.FC.cLast`, which contains `C.P.cLL⁻¹` for an arbitrary package, and (b) `LogSmallConstantBounds.Par` (R04i), where `k m t f n Nr : ℕ`, `L x b' η S : ℝ` are arbitrary and `w''`, `lstar`, `lJ`, `kmax = ⌊2 b / lstar⌋₊`, `kap l = ⌊h / (l - 1)⌋₊`, `d0 = sInf {...}`, `Real.log (3 h)`, `Real.log (h / l)` are total functions. R01a therefore now covers R04a to R04h only and says so.

Cross-batch note for the auditor of P0_S2_b (not edited by me): R04d "window for s_g" (C_0 = 0), R04f (5) (c_LL^{-1} in a package with c_LL = 0) and R04i (derived numbers of a non-admissible or negative-ℓ* parameter list; natural-number floor `⌊·⌋₊` in k_max and ϰ) carry Lean totality conventions that are not stated there.

### P0.S2.R02 (DEVIATION in the descriptive item (5), corrected)

Items (1) to (4) are EXACT: `Scale` (`1 < x`, `0 < eps`, `eps < 1/52`, `1 ≤ J`), `ez L b a X' b' w'' X'' p0 (A = 26) delta1`; `Frame` (`Idx ord = Fin ord`, so n ≥ 1; `h0` surjective onto `Additive (HGrp e)`, `HGrp e = (ZMod (2^(e+2)))ˣ ⧸ zpowers (-1)`; `∀ k : ℤ, h0 (k • gen0) = 0 → k • gen0 = 0`), `Psi = chD.ker`, `tau1`, `tau2`, `n0 = addOrderOf a0`, `o = ord / n0`; `Ranks` (ten axioms, `k + m - 1 + 5 ≤ t`), `N rankY rankX' rS sigY0 sigW`, and `Spaces.X_rank`, `X'_rank`, `Y_rank`, `W_rank`, `W_sigval`, `baseSpace_signature_eq` for the meaning given to them; `RankVal`, `TOv`, `nWv`. The claim "for x ≥ 1000^1000: x^377 ≤ t ≤ x^401" is the witness of `GlobalTheory.EX.rank_basic_bounds` (`refine ⟨(1000 : ℝ) ^ (1000 : ℝ), ...⟩`, PR), a correctly proved explicit form of an existential in Lean.

Item (5): `HostVal` has `((R.k : ℝ) * s.b) ^ 8 ≤ H.g i ∧ H.g i ≤ 2 * ((R.k : ℝ) * s.b) ^ 8` (constructed points only). `SizeG` has `(k b)^8 ≤ g i ∧ g i ≤ 2 g j ∧ log (g i) ≤ x^θ L`, which allows g_i up to b^{x^θ}. `ParameterChoice'.g_Y` gives `∃ Y, (k b)^8 ≤ Y ∧ ... ∧ log Y ≤ CYL * L ∧ ∀ i, Y ≤ g i ∧ g i ≤ 2 Y`. The text now distinguishes the three situations.

### P0.S2.R04 (WRONG at one expression, two deviations, corrected)

Level 1. `UpperTheory.Comparison₂.koOf (Λ : Level) := ∑ ψ ∈ Λ.KEPT, ‖An.logDerivativeAtOne ψ.χ‖`, `An.logDerivativeAtOne χ := deriv (LFunction χ) 1 / LFunction χ 1`, `Level.cyc ψ := Level.ofSub (zpowers ψ.χ)`, `KSet.one_mem : PChar.one ∈ KEPT`. The term of the trivial character is `deriv riemannZeta 1 / riemannZeta 1`; Mathlib's ζ is not continuous at 1, so the derivative is 0 by convention and the term is 0. On paper the term is undefined, and Part I (P1_S5, definition of K_o) writes the sum over ξ ≠ 1. Corrected to ξ ≠ 1.

Level 2 (checked against the Lean as requested). `GlobalTheory.Fc.TopShapeAlt` and `GlobalTheory.Fc.HypsAlt` (PR): the record is quantified as `𝒜 : FamClass`, `cT : ℝ → ℝ → ℝ`, `hEx : MinkDiv → ExS 𝒜 cT`, `σ : RawSel BundleCondition 𝒜`, ..., `c30 : List ℝ → CountingConstants`, `hc30 : ∀ Fm, 0 ≤ (c30 Fm.cOut).C ∧ 2 * (Fm.CYL + 1) ≤ (c30 Fm.cOut).A`, ..., `cIc : ℝ`, `hcI : 0 < cIc`, and only then `la G` (the character enters through `G = GChi ψ` in `zeroFreeAll_of_topG`). Hence: independence of ψ is true; c_30 is a function of the list c_out (deviation, corrected); `RawSel` is `∀ Fm, 𝒜 Fm → ∀ x (hx : Fm.x1 < x) (i : Fm.Ix x), Bd ...`, so σ is given at x > x_F (corrected). `cTmin y := max 11 (16 + 3 * max 5 (y + 1))` and `hTu_cTmin_of_genusMass : ... R1.H_hTu (fun _ y => cTmin y) 𝒜` confirm c_T; c_T(ε,9) = max(11, 16 + 30) = 46. NOT CHECKED: what a "bundle" of `BundleCondition` contains ("automorphic realisation"), and the pointer to P14.S4.R15.

Level 8 (checked). `FamilyClassConnected ℰ := ∃ eD eL ε₁, 0 < ε₁ ∧ ∀ eps, 0 < eps → eps < ε₁ → ∃ Fm, ℰ Fm ∧ ∃ K cHH eK CL x0, ∀ x ≥ x0, x ∈ Fm.Win → ChainTied Fm eD eL K cHH eK CL x`: the four constants come after the family. Values: `UpperTheory.Top.topDesWin ... 2 3 2 0` in `shape_closed_link_n_of_green` gives (C_abs, C_0, e_D, e_L) = (2, 3, 2, 0); `FamGLmin.link8` gives `LinkGLOBAL Fm Cabs CH C0 Cabs 0`; `linkCore` (LossesSmallShares.lean:59, called from LinkMin.lean:720 and LossesSmallShares.lean:510) has the witness `⟨max Cd 0 + Cc + Cs + C1 + Cl + 6, CH, eK, C5, Fm.x1 + 1 + ..., _⟩`, so c_HH = C_H and C_L = C_5; C_5 = 4 by `supplyOfAdmOf` (`refine ⟨CT2, C8, 4, c6, Cb, x1, ...⟩`) and `designS` (C_5 is taken from the kit statement). EXACT. (I read the witness line of `linkCore` and its two call sites, not the whole chain from `link8` down.)

Level 9 (checked). `windowInequality_of_artinInputs`: threshold `max x1 (max x0 xE)` with `x1` from `core_gm Λ eD eL K cHH eK C eps`, `x0` the tying threshold, `xE = Fm.x1 + 1` from `eFamC_of_cls` (`⟨4, Fm.x1 + 1, ...⟩`); `core_gm` takes `max x₁ (max x₂ x₃)` with `x₁` from `Deduction.ch_core (max (eD + eL) 0 + 3) eps C (koOf Λ) ...` (Theorem B with c = 5, C = 4), `x₂` from `large_x_eventually eps K cHH eK` (`LargeX x ε K cHH eK := log x ≤ x^ε ∧ 200 (1+K)^2 (1+cHH) (1+eK) ≤ x^ε`), and `x₃` with `1 + 4 o ≤ x^ε` (absorbed in Theorem B on paper, Section 1, Step 4). The four items of the printed level are therefore right; the symbol x_1(ψ,ε,5) was not that of Theorem B (res:P0.S1.R05: x_1(ψ,ε,c,C)) and is corrected to x_1(ψ,ε,c,4), c = 5.

Level 11 (checked as far as the Lean of this section goes). The ledger entries are the fields `gain F E tau io` of `SizeData₂`, functions of the places; the class of p is `Host.cls p = primeClass H p`, determined by the host. NOT CHECKED: "per prime ℓ and twisted place: the rows of the table of Link N (Part XI)" (the table is an object of Part XI; in `D7` the corresponding data are `nd : NData`, `ntw : NTw` with primes `nd.l i`, `ntw.l i`).

Other levels, re-read by me: level 0 (`stdConst`, `Std`, `FamP.fixed`, `Lwv`, `link_gl`), level 1 (`fieldChi`: `1 ≤ c`, `φ.ord = c * 2 ^ e` for `e ≥ e0`), level 3 (`designS`: `min ε0 (1/53)`; `topDesWin`: `min ε1 ε3`), level 4 (`level_of_tiedWin`, `exists_small_eps (eD + eL + 7)`), level 5 (`thrTu K t = ⟨K.pre, K.t, fun l => K.mid (l.set 13 t), fun l => K.last (l.set 13 t)⟩`), level 6 (`VWinAt`, `supplyOfAdmOf`: C0 = J + o + 8N, `HostExW (3/2)`), level 7 (`ParEv`, `EvP` with `κ.Pos →`, `KitCPW`, `exists_std_large`, `designS` lines 28 to 35 and 89 to 96, `FC.cOut` with last entry `Cpde`), level 10 (`PairWin`, `PairRow`, `X1`, `X2`, `HostVal`, `HostGood`, `Val`, `h0v`, `Delv`, `Lwv`), rule (ii) (`LinkIRR`: `delp ≤ exp (-(x ^ (Fm.ez / 7)))`). NOT CHECKED: in (7d) "the scale set is derived from the host supply on S" and "two passes and a wall condition" in level 10; rule (v) (`validForConstructedPointClasses_eventuallyWorkingClass`, read by the referee, not by me).

Letter clash (fault (d)): p is a real number in (7b) and a prime in level 11. P0_S2_b uses the same p in R04f, so I did not rename it; a note was added in (7b).

## R04c: the 23 size conditions, compared one by one with `Formalism/SharpRestriction/ElevenLe.lean`

I compared every condition with the Lean record, one by one. `SizesAt L := SizeN L ∧ SizeM L ∧ SizeK L ∧ SizeKRel L ∧ SizeT L ∧ SizeCond L ∧ SizeQD L ∧ SizeTT L ∧ SizeLa L ∧ SizeRho L ∧ SizeBot L ∧ SizeDe2 L ∧ SizeLw L ∧ SizeEta L ∧ SizeNodes L ∧ SizeLstar L ∧ SizeDel L ∧ SizeW L ∧ SizeBm L ∧ SizeXpp L ∧ SizeG L ∧ SizePde L ∧ SizeWords L ∧ 11 ≤ D.host.splitBound` (23 conjuncts and the split bound, in the printed order). Auxiliaries: `szTh = eps/100`, `szNst = 2 n delta1`, `szlA = k x^eps / (m de2)`, `szlStar` = ℓ*, `szCond = QS q d`, `rankBudget R x ε = n x^(-ε)`, `Host.v = rdE / 2`.

| printed | Lean conjunct | result |
|---|---|---|
| (Z1) | `SizeN`: `x^(2+8ε−θ) ≤ n ∧ n ≤ x^(2+8ε+θ)` | same |
| (Z2) | `SizeM`: `x^(−θ) √(x δ1) ≤ m ∧ m ≤ x^θ √(x δ1)` | same |
| (Z3) | `SizeK`: `x^(9/2+10ε−θ) ≤ k ∧ k ≤ x^(9/2+10ε+θ)` | same |
| (Z4a) | `x^θ m^5 f L x^ε ≤ k` | same |
| (Z4b) | `8 CGam m^5 f L ≤ k` | same |
| (Z4c) | `k ≤ √x · n · rankBudget` | same (R_0 = n x^(−ε)) |
| (Z4d) | `√(k/m) ≤ rankBudget` | same |
| (Z4e) | `m^2 L ≤ k` | same |
| (Z4f) | `m √x log x ≤ k` | same |
| (Z4g) | `x^θ m^6 L ≤ k log k` | same |
| (Z4h) | `x^θ m^3 L log rdE ≤ k * Real.log k ^ 2` | same (the square is on log k only) |
| (Z4i) | `log f ≤ √rS` | same |
| (Z4j) | `Real.log f ^ 2 ≤ m^2 L` | same |
| (Z4k) | `x^θ log (log b) ≤ r f log r` | same |
| (Z4l) | `x^θ L ≤ f log k` | same |
| (Z4m) | `f ≤ m^2 n` | same |
| (Z4n) | `f ≤ r^2` | same |
| (Z5) | `SizeT`: `1 ≤ t ∧ t ≤ x^(Ct+θ)` | same |
| (Z6) | `SizeCond`: `szCond^36 t^150 ≤ √b` | same |
| (Z7) | `SizeQD`: `x^(ez/6) ≤ log q`; `x^(ez/5−ez/100) ≤ log q`; `log q ≤ x^(ε/5+θ)`; the same two for d; `|logDerivativeAtOne| ≤ x^ε`; `1 ≤ rdE`; `rdE ≤ QS/2 · √(q d)` | same (8 clauses) |
| (Z8) | `SizeTT`: `x^(−θ) n δ1 ≤ |TT| ∧ |TT| ≤ szNst` | same |
| (Z9) | `SizeLa`: `x^ε ≤ LaG ∧ LaG ≤ x^(ε+θ)` | same |
| (Z10) | `SizeRho`: `4 szNst x^ε LaG / k + x^θ log x LaG / k ≤ x^(−2)` | same (ρ_P(x^θ)) |
| (Z11) | `SizeBot`: `∀ t, bT t ≤ b' + szNst x^ε LaG b' / k` | same |
| (Z12) | `SizeDe2`: `x^(−ε) ≤ de2` | same |
| (Z13) | `SizeLw`: `Lw ≤ Real.log x ^ 2` | same |
| (Z14a) to (Z14i) | `SizeEta`, nine clauses: `t ≤ η`; `η ≤ b/(t^3 f k^3)`; `log η ≤ x^(ε/4)`; `t η ≤ w''/x`; `m (t+1) η ≤ w''`; `m (Sc+η) ≤ w'' L`; `N_m η ≤ de2 m w''`; `η^2 r L ≤ de2 m w''^2`; `r (b'+Sc) log x · szlA ≤ de2 m b` | same, in this order |
| (Z15a) to (Z15g) | `SizeNodes`, seven clauses, each `≤ etaSz / m`: `12 b/ℓ* + 2t + 8`; `k t L`; `x^θ r^19 f^5 L`; `4 N_m^3 + 2t + 6`; `x^θ k m^(9/2)`; `2 (r + m t)^3 + t + 3`; `N_m m^10` | same, in this order |
| (Z16) | `SizeLstar`: `b' + Sc + η + b/ℓ* < ℓ*` and `2η + t + 8 b/ℓ* + 7 < ℓ*` | same (strict) |
| (Z17a) to (Z17h) | `SizeDel`, eight clauses: `N_m m^10 ≤ Del`; `x^θ m N_m ≤ Del`; `log Del ≤ x^(ε/4)/2`; `k Sc ≤ w''`; `x^θ m k Del ≤ w''`; `4 Sc ≤ LaG b'/k`; `4 x^θ k^2 Del ≤ LaG b'`; `x^θ m log (host.v) ≤ k` | same (host.v = rd_E/2) |
| (Z18) | `SizeW`: `√b ≤ w''` | same |
| (Z19) | `SizeBm`: `∀ τ, b_{m−1}(τ) ≤ 2 b_0(τ)` | same |
| (Z20) | `SizeXpp`: `∀ j τ j' τ', 1 ≤ j ≤ m → 1 ≤ j' ≤ m → wj j τ ≤ X''(n) · wj j' τ'` | same |
| (Z21) | `SizeG`: `∀ i j : Fin 2, (k b)^8 ≤ g i ∧ g i ≤ 2 g j ∧ log (g i) ≤ x^θ L` | same |
| (Z22) | `SizePde`: `log pde ≤ L ∧ log pde' ≤ L` | same |
| (Z23) | `SizeWords`: `card Word ≤ 2 ^ (k − 3)` | same (k ≥ 5, the truncated subtraction is harmless) |
| B_spl ≥ 11 | `11 ≤ D.host.splitBound` | same |
| (Z_T) | `SizeTu` (not a conjunct of `SizesAt`): `∀ u, log T_u ≤ x^θ m L` | same, and correctly said not to be a size condition |

Every logarithm, square root and real power in the list has an argument in the range of R01 (4): x > 1, k ≥ 5, r ≥ 6, f ≥ 2, rd_E > 0, η_sz > 0 (S11), Δ > 0 (`SData.Del_pos`), q, d, g_i, p_de, T_u primes, L_x > 1. The closing prose was checked against `ParameterChoice'`: `logf_le` = (Z4i), `condE_le` = (Z6), `lstar1` = first inequality of (Z16) (verbatim); `k_low`, `klogk`, `rho_le` are (Z4a), (Z4g), (Z10) with C_kLow, C_k6, C_ρ in place of x^θ; no field bounds n, m, k as (Z1) to (Z3) do. The threshold 11^{5 C_pde/ε} is the witness of `szRow_eleven_le_splitBound` (`(11 : ℝ) ^ (eps / C.P.Cpde / 5)⁻¹`).

## R04b, R04a, R03: what was compared (all EXACT)

R04b against `SizeData₂` (DataParams₂.lean:76 to 182), field by field: (S1) `sc`; (S2) `aT aT_win bT bT_ge top_u top_b` (`Scale.A / 2 = 13`); (S3) `supp gain F E tau io`, the five `_supp` fields, `gain_g`, `not_inert`, `F_conj`, `F_above`, `untwisted`; (S4) `drop drop_alt`; (S5) `b_le`; (S6) `j0 logFiveDepth_le weightLength_ge_depth`; (S7) `logDerivativeAtOne = dlogL D 1`, `chiK = quadraticChar (ZMod d)`; (S8) `split_tie o_tie QS_tie`; (S9) `NuLat`; (S10) `de2`, `thickDensity_pos`, `thickDensity_le_one`, `typeDensity_eq_card_div`, `LaG`; (S11) `Sc etaSz Sc_pos etaSz_pos Sc_eq Cc win_thick win_top win_thin cloud_gap cloud_v cloud_u be_close`; (S12) `TTw TTw_full`; (S13) `Ct t_win CGam CGam_pos Gam_eq`; (S14) `wPart wPart_ge lenMN`. Derived: `gainD Fo Ga Ee logOm (π / v = 2π / rd_E) La B0 = f m b x^ε Nc = |T2| k b x^ε / (n · n x^(−ε)) MAIN (phF) VV (Ico 1 t) vonMangoldtClassSum (range (Nat.log p a_t + 2), odd i) ZeroAbove TuGe`. The class sum is printed for primes p only; Lean defines it for all natural p and uses it at residue characteristics (`LinkG_at`), so the restriction loses nothing.

R04a: see the table. One point to record: the letter t (third rank, and bound variable in "t ∈ Top") and the letter τ (element of Ψ, and the operator cost τ(w)) carry two meanings each; the definition says so explicitly in its first paragraph. I left this as it is.

R03: host components (a1) to (a7) against `HostRaw`, `HostHyp`, `Host`, `NoRel`, `thickPlaces`, `topPlaces`, `IsThin`, `primeClass`, `psAt`, `small`, `cmType`, `emb`; family items (F1) to (F18) against every field of `FamCore` and `FamP` (and `artNum`, `wordBits`, `parConsts` (23 entries), `G.Consts` (15, `Nonneg`), `ExtraC`/`ErrC` (1 + 3), `G.rhoB`, `G.La`, `G.Nstar`, `G.N1`, `one_le_orbitWindowCount`); (d) against `cPre cOut cMid cLast` (1, 16, 10, 32 entries; C_P tenth and C_Tu fourteenth entry of c_out), `FamP.Large`, `TransportedAlt`, `Closed`, `Closed.and`, `DesignExists`, `ChosenE`, `Chosen` and its seven parts, `TuSize`, `DGamSize`, `FactDGam`. `FamCore.Windows la := ∀ y, ∃ Y, y ≤ Y ∧ ∀ x, Y ≤ x → x ≤ Y ^ la → x ∈ Win`; the printed form with Y ≥ max(y,1) is equivalent (y is universally quantified) and avoids the power of a negative base. NOT CHECKED (named with pointers to Parts II and III, not unfolded here): the remaining axioms of `HostDer`, the records `Ties`, `GatTies`, `DivX`, `G.Inst`, `G.LatInst`, `Extra`, `G.ParametersFill`, `G.LatTied`, `DV.NuDef`, `DV.NprimeDef`, `DV.RRDef`, `DV.hExpl6`, `NoGain`, and the components of `D7` beyond those used in R04a.

## Proof-level check (definitions complete, prose true)

- Symbols: every symbol of the eight definitions is defined before use or named with the place of its definition; R03 and R04 use notions defined later in the section and the opener says so. No undefined control sequence.
- Conventions that make a Lean record total: `wj` outside 1 ≤ j ≤ m (stated, R01a (v)); `sgS` with zero denominator (stated, R04a (4)); `SgWin` with C_0 = 0 (was missing, now R01a (iv)); `koOf` at the trivial character (was missing, now level 1 of R04); natural subtractions `k - 1`, `k - 2`, `k - 3`, `m / 2 - 1`, `k + m - 1` (R01a (iii)); `Nat.log p a_t` for primes p and a_t ≥ a > 1; `⌊x^(ez/5)⌋₊`, `⌈x^377⌉₊`, `nWv` with non-negative arguments; `pde % 15 = 1` (R01a (vi)).
- Prose claims between the definitions, checked in Lean: "points with x ≤ x_F are subject to no condition beyond (F2), (F4), (F7), (F11), (F12)" (true: exactly the fields of `FamCore`/`FamP` without the hypothesis `x1 < x`); "Λ_G = G_K.La · N_1^2 log a at constructed points" (`Val.La_eq`); "each level depends only on the earlier ones" (true after the correction of level 2); the closing paragraph of R04c (true, see above); the opener (five lemma labels exist in P0_S2_b).
